const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const {webcrypto}=require('node:crypto');
class Element {
 constructor(tag){this.tag=tag;this.children=[];this.handlers={};this.attributes={};this.value='';this.textContent='';this.dataset={};this.hidden=false;}
 append(...items){for(const x of items){this.children.push(x);if(this.tag==='select'&&this.children.length===1)this.value=x.value;}}
 after(){}
 replaceChildren(...items){this.children=items;}
 setAttribute(k,v){this.attributes[k]=v;}
 addEventListener(k,v){this.handlers[k]=v;}
 async fire(k='click'){return this.handlers[k]?.({target:this});}
}
const flush=()=>new Promise(r=>setImmediate(r));
async function mount(shared){
 const elements=[],app=new Element('div');app.dataset.mode='workspace';
 const create=tag=>{const e=new Element(tag);elements.push(e);return e;};
 const document={scripts:[{src:'https://handbook.example/assets/database.js'}],baseURI:'https://handbook.example/',getElementById:()=>app,querySelector:()=>null,querySelectorAll:()=>[],createElement:create,createTextNode:t=>({textContent:t})};
 const data={chapters:[{id:'gu/kidney/mrcc',title:'Metastatic RCC',href:'gu/kidney/mrcc.html',markdown:'Published',content_hash:'h'}]};
 const window={addEventListener:()=>{}};
 const localStorage={getItem:k=>shared.storage.get(k)||null,setItem:(k,v)=>shared.storage.set(k,v)};
 const fetch=async(url,opts={})=>{assert.equal(opts.credentials,'same-origin');assert.equal(opts.cache,'no-store');const u=new URL(url);let payload;
 if(u.pathname.endsWith('evidence-db.json'))payload=data;
 else if(u.pathname.endsWith('/session'))payload={signed_in:shared.signedIn,display_name:'Alex'};
 else if(u.pathname.endsWith('/notes')){
  if(!shared.signedIn)return {ok:false,json:async()=>({error:'SIGN_IN_REQUIRED'})};
  if(opts.method==='POST'){const n=JSON.parse(opts.body);shared.posts++;shared.notes.set(n.id,{...n,updated_at:new Date().toISOString(),status:n.status||'open'});if(shared.dropResponse)throw Error('Connection lost');payload={id:n.id};}
  else {if(shared.readFailure)throw Error('Readback unavailable');payload=[...shared.notes.values()];}
 }else payload=[];
 return {ok:true,json:async()=>payload};};
 // Static evidence fetch is unrelated to the authenticated API fetch contract.
 const wrappedFetch=(url,opts)=>String(url).endsWith('evidence-db.json')?Promise.resolve({ok:true,json:async()=>data}):fetch(url,opts);
 vm.runInNewContext(fs.readFileSync(require('node:path').join(__dirname,'../scripts/assets/database.js'),'utf8'),{document,window,localStorage,location:new URL('https://handbook.example/workspace?chapter=gu%2Fkidney%2Fmrcc'),URL,fetch:wrappedFetch,crypto:webcrypto,Blob,setTimeout});
 await flush();await flush();
 return {elements,field:label=>elements.find(e=>e.attributes['aria-label']===label),button:label=>elements.find(e=>e.tag==='button'&&e.textContent===label),text:()=>elements.map(e=>e.textContent).join('\n')};
}
(async()=>{
 const shared={storage:new Map(),notes:new Map(),signedIn:false,posts:0};
 let x=await mount(shared);const comment='Should include section discussing role of: Cytoreductive nephrectomy and metastasis-directed therapy';
 x.field('Note text').value=comment;await x.field('Note text').fire('input');await x.button('Save comment').fire();
 assert.equal(shared.notes.size,0);assert.equal(x.field('Note text').value,comment);assert.match(x.text(),/not confirmed saved/);
 x=await mount(shared);assert.equal(x.field('Note text').value,comment);assert.match(x.text(),/Restored unfinished/);
 shared.signedIn=true;shared.dropResponse=true;await x.button('Save comment').fire();assert.equal(shared.notes.size,1);assert.equal(x.field('Note text').value,comment);
 shared.dropResponse=false;shared.readFailure=true;await x.button('Save comment').fire();assert.equal(shared.notes.size,1);assert.equal(x.field('Note text').value,comment);assert.doesNotMatch(x.text(),/Saved to your account and verified/);
 shared.readFailure=false;await x.button('Save comment').fire();assert.equal(shared.notes.size,1);assert.equal(x.field('Note text').value,'');assert.match(x.text(),/Saved to your account and verified/);
 x=await mount(shared);assert(x.elements.some(e=>e.textContent===comment));assert.equal(x.field('Note text').value,'');
 await x.button('Implement edit').fire();assert.equal([...shared.notes.values()][0].status,'implementation-requested');assert.match(x.text(),/Queued for evidence verification/);
 x=await mount(shared);assert.equal(x.button('Queued for implementation').disabled,true);assert.equal(shared.notes.size,1);
 const saved=[...shared.notes.values()][0];shared.notes.set(saved.id,{...saved,status:'incorporated'});x=await mount(shared);assert.equal(x.button('Implemented and published').disabled,true);
 console.log('PASS: implementation request persisted across reload with duplicate prevention;  signed-out draft recovery, session reuse, uncertain-write retry without duplicate, readback failure retention, verified save and persistence after reload.');
})().catch(e=>{console.error(e);process.exitCode=1;});
