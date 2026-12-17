from pathlib import Path
import json,hashlib
topics=json.loads(Path('topics/index.json').read_text())['topics']
report_path=Path('docs/topic-build-report.json')
report=json.loads(report_path.read_text())
assert len(topics)==len(report['pages'])==669
by={t['slug']:t for t in topics}
for r in report['pages']:
    t=by[r['slug']];p=Path('docs')/r['page']/'index.html'
    old=p.read_text()
    oldtext='<p>Direct cloud feedback for this topic is not yet enabled; the existing GitHub entry is available. / 此主题云端留言尚未启用，可使用原有GitHub入口。</p>'
    assert old.count(oldtext)==1 and 'data-aik-topic=' not in old
    block='<div data-aik-topic="'+t['id']+'"><p>Cloud feedback is enabled only when the service is ready; the GitHub entry above remains available. / 云端服务就绪后显示直接留言表单，现有GitHub入口继续可用。</p></div><p><a href="../../feedback-v3.json">Cloud feedback API scope and availability / 云端反馈接口及可用性</a></p><p>Script-enabled pages may send an anonymous aggregate visit signal. / 启用脚本的网页可能发送匿名访问计数信号。</p><script src="../../topic-feedback.js" defer></script>'
    new=old.replace(oldtext,block)
    assert new.replace(block,oldtext)==old
    p.write_text(new,encoding='utf-8')
    r['page_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
report['cloud_forms']='669 topic pages prepared with runtime capability guard and GitHub fallback; original two pilot pages unchanged'
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
assert len(list(Path('docs/topics').glob('*/index.html')))==669
print('PASS: 669 guarded page integrations; no live Worker deployment claimed.')
