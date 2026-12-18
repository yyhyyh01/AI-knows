function evaluate(text) {
  const events = [];
  let data = [];
  for (const m of text.matchAll(/([^\r\n]*)(\r\n|\r|\n)/g)) {
    const line=m[1];
    if (!line) {
      if (data.length) events.push(JSON.parse(data.join("\n")));
      data=[];
    } else if(line.startsWith("data:")) data.push(line.slice(5).replace(/^ /,""));
  }
  let preview="", terminal=null, responseStatus=null;
  for (const event of events) {
    if (terminal) throw new Error("Unexpected event after terminal");
    if (event.type==="response.output_text.delta") preview+=event.delta;
    if (["response.completed","response.incomplete","response.failed","error"].includes(event.type)) { terminal=event.type; responseStatus=event.response?.status ?? null; }
  }
  return {preview, terminal, responseStatus, transportComplete:terminal==="response.completed" && responseStatus==="completed"};
}
const delta='data: {"type":"response.output_text.delta",\r\ndata: "delta":"海湾"}\r\n\r\n';
const frame=(type,status)=>"data: "+JSON.stringify(status?{type,response:{status}}:{type})+"\n\n";
const completed=frame("response.completed","completed");
const cases=[
 ["completed",delta+completed,true],
 ["clean EOF after delta",delta,false],
 ["unterminated final frame",delta+completed.slice(0,-1),false],
 ["explicit incomplete",delta+frame("response.incomplete","incomplete"),false],
 ["explicit failed",delta+frame("response.failed","failed"),false],
 ["explicit error",delta+frame("error"),false],
 ["inconsistent final status",delta+frame("response.completed","incomplete"),false]
];
const results=cases.map(([name,wire,expected])=>{
  const r=evaluate(wire), naiveAccept=r.preview.length>0;
  if (r.transportComplete!==expected || !naiveAccept || r.preview!=="海湾") throw Error(name);
  return {name,...r,naiveAccept};
});
console.log(JSON.stringify(results,null,2));
