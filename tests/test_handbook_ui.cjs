// Interaction checks without navigating or starting a browser/server.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const { webcrypto } = require('node:crypto');
class Element {
  constructor() { this.children=[]; this.handlers={}; this.attributes={}; this.textContent=''; this.value=''; this.dataset={}; this.open=false; this.style={}; }
  appendChild(x) { this.children.push(x); return x; }
  append(...xs) { this.children.push(...xs); }
  replaceChildren(...xs) { this.children=xs; }
  addEventListener(name, fn) { this.handlers[name]=fn; }
  setAttribute(k,v) { this.attributes[k]=v; }
  focus() {} select() {} remove() {} click() {} showModal() { this.open=true; }
  async fire(name='click') { return this.handlers[name]?.({target:this}); }
}
function mount(storage, chapter=true) {
  const ids={}; for(const id of ['review-dialog','review-note','review-status','review-context','review-notes-list','review-save','review-copy','review-export','saved-chapters-list','chapter-save','chapter-print']) ids[id]=new Element();
  const article=new Element(); article.dataset={chapterTitle:'Prostate → mHSPC',chapterPath:'gu/prostate/mhspc.html',chapterSource:'pathways/gu/prostate/mHSPC/evidence.md'};
  const opener=new Element(); const nav=new Element(); const copied=[];
  const document={scripts:[{src:'https://handbook.example/assets/handbook.js'}],baseURI:'https://handbook.example/',body:new Element(),getElementById:id=>ids[id]||null,querySelector:s=>s.startsWith('article')?(chapter?article:null):nav,querySelectorAll:()=>[opener],createElement:()=>new Element()};
  const window={location:{href:'https://handbook.example/'+(chapter?'gu/prostate/mhspc.html':'index.html')},getSelection:()=>'',matchMedia:()=>({matches:false}),addEventListener:()=>{},print:()=>{window.printed=true;}};
  vm.runInNewContext(fs.readFileSync(require('node:path').join(__dirname,'../scripts/assets/handbook.js'),'utf8'),{document,window,localStorage:storage,URL,crypto:webcrypto,navigator:{clipboard:{writeText:async s=>copied.push(s)}},Blob,setTimeout});
  return {ids,opener,copied,window};
}
(async()=>{
  const data=new Map(); const storage={getItem:k=>data.get(k)||null,setItem:(k,v)=>data.set(k,v)};
  const x=mount(storage); await x.ids['chapter-save'].fire(); assert.equal(x.ids['chapter-save'].attributes['aria-pressed'],'true');
  const home=mount(storage,false); assert.equal(home.ids['saved-chapters-list'].children[0].children[0].textContent,'Prostate → mHSPC');
  await x.opener.fire(); assert(x.ids['review-dialog'].open);
  x.ids['review-note'].value='<img src=x onerror=alert(1)> Check the SWOG survival endpoint.';
  await x.ids['review-save'].fire(); assert.equal(JSON.parse(data.get('med-onc-handbook.notes.v1'))[0].source,'pathways/gu/prostate/mHSPC/evidence.md');
  const note=x.ids['review-notes-list'].children[0].children[1]; assert.equal(note.textContent,x.ids['review-note'].value); assert.equal(note.children.length,0);
  await x.ids['review-copy'].fire(); assert.match(x.copied[0],/Canonical source: pathways\/gu\/prostate\/mHSPC\/evidence.md/); assert.match(x.copied[0],/primary-source citation standards/); assert.match(x.copied[0],/Check the SWOG/);
  const fresh=mount(storage); await fresh.opener.fire(); assert.equal(fresh.ids['review-notes-list'].children.length,1);
  await fresh.ids['review-notes-list'].children[0].children[2].fire(); assert.equal(JSON.parse(data.get('med-onc-handbook.notes.v1')).length,0);
  await x.ids['chapter-save'].fire(); assert.equal(x.ids['chapter-save'].attributes['aria-pressed'],'false');
  await x.ids['chapter-print'].fire(); assert(x.window.printed);
  const blocked=mount({getItem:()=>{throw Error('blocked')},setItem:()=>{throw Error('blocked')}}); blocked.ids['review-note'].value='A proposed revision'; await blocked.ids['review-save'].fire(); assert.match(blocked.ids['review-status'].textContent,/storage is unavailable/); await blocked.ids['review-copy'].fire(); assert.equal(blocked.copied.length,1);
  console.log('Handbook interactions passed: chapter persistence/toggle, safe note rendering, note persistence/removal, contextual edit request, print action, blocked-storage recovery.');
})().catch(e=>{console.error(e);process.exitCode=1});
