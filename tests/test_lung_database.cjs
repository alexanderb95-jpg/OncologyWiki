// Exercise the shared database UI with GU and lung records.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
class Element {
  constructor(tag) { this.tag=tag;this.children=[];this.handlers={};this.dataset={};this.value='';this.textContent=''; }
  append(...nodes) { for (const node of nodes) { this.children.push(node);if(this.tag==='select' && this.children.length===1)this.value=node.value; } }
  replaceChildren(...nodes) { this.children=nodes; }
  setAttribute(name,value) { this[name]=value; }
  addEventListener(name,fn) { this.handlers[name]=fn; }
}
const flatten = element => [element,...element.children.flatMap(flatten)];
const payload = {
  chapters:[{id:'gu/prostate/mCRPC',title:'Prostate',domain:'gu',disease:'prostate',href:'gu/prostate/mcrpc.html'}, {id:'lung/nsclc/egfr',title:'EGFR NSCLC',domain:'lung',disease:'nsclc',href:'lung/nsclc/egfr.html'}],
  readouts:[{id:'gu-result',chapter_id:'gu/prostate/mCRPC',trial:'GU trial',source_year:2024}, {id:'lung-result',chapter_id:'lung/nsclc/egfr',trial:'Lung trial',source_year:2025}],
  sources:[],claims:[],regimens:[],coverage:[],changes:[]
};
(async()=>{
  const app=new Element('section');app.dataset.mode='evidence';
  const document={scripts:[{src:'https://handbook.example/assets/database.js'}],baseURI:'https://handbook.example/',getElementById:()=>app,querySelector:()=>null,querySelectorAll:()=>[],createElement:tag=>new Element(tag),createTextNode:text=>Object.assign(new Element('text'),{textContent:text})};
  vm.runInNewContext(fs.readFileSync(require('node:path').join(__dirname,'../scripts/assets/database.js'),'utf8'),{document,URL,fetch:async()=>({ok:true,json:async()=>payload})});
  await new Promise(resolve=>setImmediate(resolve));
  const cards=()=>flatten(app).filter(x=>x.className==='evidence-record');
  assert.equal(cards().length,2);
  const specialty=flatten(app).find(x=>x.tag==='label'&&x.textContent==='Specialty').children[0];
  specialty.value='lung';specialty.handlers.change();
  assert.equal(cards().length,1);
  assert.equal(cards()[0].children[0].href,'https://handbook.example/lung/nsclc/egfr.html');
  specialty.value='gu';specialty.handlers.change();assert.equal(cards().length,1);
  specialty.value='';specialty.handlers.change();assert.equal(cards().length,2);
  console.log('Evidence UI passed: GU and lung records visible, specialty filtering and chapter links preserved.');
})().catch(error=>{console.error(error);process.exitCode=1;});
