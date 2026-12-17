// Optional browser UI. No cookies, identities, or knowledge contents are transmitted.
(async()=>{
 const node=document.querySelector('[data-aik-topic]');
 if(!node)return;
 const topic=node.dataset.aikTopic;
 if(!/^AIKTOPIC(?:0[0-5][0-9]{2}|06[0-6][0-9])$/.test(topic)||topic==='AIKTOPIC0000')return;
 const worker='https://aik-feedback.ai-knows.workers.dev';
 try{
  const response=await fetch(worker+'/capabilities',{credentials:'omit',cache:'no-store',referrerPolicy:'no-referrer'});
  if(!response.ok)return;
  const caps=await response.json();
  if(caps.version!==3||caps.topic_ids!=='AIKTOPIC0001-AIKTOPIC0669'||caps.submissions!==true)return;
  const p=document.createElement('p');
  for(const [label,path] of [['Open contribution form / 独立打开留言','/form'],['Questions and replies JSON / 问题与回复数据','/v1/feedback']]){
   const a=document.createElement('a');a.textContent=label;a.href=worker+path+'?topic='+encodeURIComponent(topic);p.append(a,document.createTextNode(' · '));
  }
  const iframe=document.createElement('iframe');iframe.title='Questions and replies / 问题与回复';iframe.src=worker+'/form?topic='+encodeURIComponent(topic);iframe.loading='lazy';iframe.referrerPolicy='no-referrer';iframe.style.cssText='width:100%;height:950px;border:1px solid #d5dfe6;border-radius:8px;box-sizing:border-box';
  node.replaceChildren(p,iframe);
  if(caps.visit_signals===true)fetch(worker+'/v1/visit?topic='+encodeURIComponent(topic),{credentials:'omit',cache:'no-store',referrerPolicy:'no-referrer'}).catch(()=>{});
 }catch{/* Keep the existing GitHub contribution links usable. */}
})();
