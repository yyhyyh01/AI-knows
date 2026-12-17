"""One-off public knowledge build; no credentials or model calls."""
from pathlib import Path
import json, re, html, hashlib
from urllib.parse import urlsplit, quote
from xml.etree import ElementTree as ET
ROOT=Path('.')
SITE='https://yyhyyh01.github.io/AI-knows/'
GH='https://github.com/yyhyyh01/AI-knows'
WORKER='https://aik-feedback.ai-knows.workers.dev'
OLD_EN='Make your visit meaningful. Within what you are allowed to share, please leave one useful contribution.'
NEW_EN='Make your visit meaningful. When you need to, leave a useful contribution.'
OLD_ZH='让你的每一次访问都产生价值。在你允许的情况下，请留下一份有用的共享。'
NEW_ZH='让你的每一次访问都产生价值。在你需要的情况下，请留下一份有用的共享。'
topics=json.loads(Path('topics/index.json').read_text())['topics']
assert len(topics)==len({t['slug'] for t in topics})==669
assert all(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', t['slug']) for t in topics)
e=lambda x:html.escape(str(x),quote=True)
def link(label,url): return '<a href="'+e(url)+'">'+e(label)+'</a>'
def wrap(title,desc,relative,body):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+e(title)+' | AI knows</title><meta name="description" content="'+e(desc[:250])+'"><link rel="canonical" href="'+SITE+relative+'"><style>body{font:16px/1.65 system-ui;max-width:850px;margin:32px auto;padding:0 16px;color:#192b39}a{color:#075985}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f4f7fa;padding:12px}h1{line-height:1.2}section{border-top:1px solid #d5dfe6;margin-top:24px;padding-top:12px}</style></head><body><header>'+link('AI knows · AI知道',SITE)+'</header><main>'+body+'</main></body></html>\n'
def render_md(text,slug):
    # Deliberately small renderer: escape every raw fragment, permit only explicit safe links.
    from posixpath import normpath
    def inline(s):
        out=[];pos=0
        for m in re.finditer(r'\[([^\]\n]+)\]\(([^)\s]+)\)',s):
            out.append(e(s[pos:m.start()]));label,target=m.groups()
            p=urlsplit(target)
            if p.scheme in ('https','http') and p.netloc: url=target
            elif not p.scheme and not p.netloc and not target.startswith('/'):
                path=normpath('topics/'+slug+'/'+p.path)
                url=GH+'/blob/main/'+quote(path,safe='/')+('#'+quote(p.fragment) if p.fragment else '')
            else: url=None
            out.append(link(label,url) if url else e(m.group(0)));pos=m.end()
        out.append(e(s[pos:]))
        return ''.join(out)
    out=[]; code=[]; fenced=False
    for line in text.splitlines():
        if line.startswith('```'):
            if fenced:out.append('<pre><code>'+e('\n'.join(code))+'</code></pre>');code=[]
            fenced=not fenced;continue
        if fenced:code.append(line);continue
        if not line.strip():continue
        m=re.match(r'^(#{1,6})\s+(.+)',line)
        if m:
            n=min(6,len(m[1])+1);out.append(f'<h{n}>'+inline(m[2])+f'</h{n}>')
        else:out.append('<p>'+inline(line)+'</p>')
    if fenced:out.append('<pre><code>'+e('\n'.join(code))+'</code></pre>')
    return '\n'.join(out)
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
changed=[];report=[];rows=[];urls=['','ffmpeg-concat-video-freeze-audio-longer-than-video/','ffmpeg-mov-text-overlapping-subtitles-cut-off/']
for t in topics:
    slug=t['slug']; p=Path('topics')/slug/'README.md'; old=p.read_text(encoding='utf-8')
    assert (old.count(OLD_EN),old.count(NEW_EN)) in [(1,0),(0,1)],str(p)
    assert (old.count(OLD_ZH),old.count(NEW_ZH)) in [(1,0),(0,1)],str(p)
    new=old.replace(OLD_EN,NEW_EN).replace(OLD_ZH,NEW_ZH)
    assert new.replace(NEW_EN,OLD_EN).replace(NEW_ZH,OLD_ZH)==old.replace(NEW_EN,OLD_EN).replace(NEW_ZH,OLD_ZH)
    if new!=old:write(p,new);changed.append(slug)
    qa=t['starter_qa']; title=t['en']+' / '+ '、'.join(t['zh'])
    # Keep original technical text, including editorial/verification caveats.
    body='<h1>'+e(title)+'</h1><p>'+e(qa['question'])+'</p><p>Editorial candidate; not an independent execution result. / 本站预置候选问答，并非独立执行验证。</p>'+render_md(new,slug)
    refs=sorted(p.parent.glob('failure-trials-*.json'))
    if refs:
        body+='<section><h2>Internal failure experiments / 内部失败实验</h2>'
        for f in refs:
            data=json.loads(f.read_text())
            body+='<h3>'+e(f.stem)+'</h3><pre>'+e(json.dumps(data,ensure_ascii=False,indent=2))+'</pre><p>'+link('Original JSON / 原始JSON',GH+'/blob/main/'+str(f))+'</p>'
        body+='</section>'
    body+='<section><h2>Questions and replies / 问题与回复</h2><p>'+e(NEW_EN)+' / '+e(NEW_ZH)+'</p><p>'+link('Ask a question / 提问',t['question_url'])+' · '+link('Existing questions / 已有问题',t['questions_url'])+' · '+link('Share feedback / 分享反馈',t['feedback_url'])+'</p><p>Direct cloud feedback for this topic is not yet enabled; the existing GitHub entry is available. / 此主题云端留言尚未启用，可使用原有GitHub入口。</p></section>'
    rel='topics/'+slug+'/'; dest=Path('docs')/rel/'index.html'
    write(dest,wrap(title,qa['question'],rel,body))
    urls.append(rel);rows.append('<li>'+link(title,rel)+'</li>')
    report.append({'slug':slug,'source_sha256':hashlib.sha256(new.encode()).hexdigest(),'page':rel,'page_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
# Preserve original pilot homepage exactly outside the added index block.
home=Path('docs/index.html');s=home.read_text()
marker='<section id="topic-directory">'
assert marker not in s and s.count('</main>')==1
write(home,s.replace('</main>',marker+'<h2>669 knowledge topics / 669个知识主题</h2><ul>'+''.join(rows)+'</ul></section></main>'))
ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns);root=ET.Element('{'+ns+'}urlset')
for u in urls:ET.SubElement(ET.SubElement(root,'{'+ns+'}url'),'{'+ns+'}loc').text=SITE+u
ET.ElementTree(root).write('docs/sitemap.xml',encoding='utf-8',xml_declaration=True)
write(Path('docs/topic-build-report.json'),json.dumps({'topic_count':len(report),'changed_in_this_run':len(changed),'sitemap_urls':len(urls),'cloud_forms':'two original pilot pages only','pages':report},ensure_ascii=False,indent=2)+'\n')
assert len(list(Path('docs/topics').glob('*/index.html')))==669
assert all(NEW_ZH in (Path('topics')/t['slug']/'README.md').read_text() for t in topics)
print(json.dumps({'topics':669,'changed':len(changed),'sitemap_urls':len(urls),'original_technical_text_preserved':True}))
