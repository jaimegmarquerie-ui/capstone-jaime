// Runs the three Code nodes of n8n/workflow.json in order, outside n8n, to show the logic works.
const wf=JSON.parse(require('fs').readFileSync(__dirname+'/workflow.json','utf8'));
const code=n=>wf.nodes.find(x=>x.name===n).parameters.jsCode;
let items=new Function(code('Sample inquiries'))();
items=items.map(it=>new Function('$json',code('AI classify (MOCK)'))(it.json));
items=items.map(it=>new Function('$json',code('Deadline and checklist (code)'))(it.json));
console.log(JSON.stringify(items.map(i=>i.json),null,2));
