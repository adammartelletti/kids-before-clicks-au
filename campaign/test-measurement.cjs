const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const src=fs.readFileSync('public/measurement.js','utf8');
for(const [choice,path,gpc,expected] of [[null,'/',false,0],['no','/',false,0],['yes','/',false,1],['yes','/',true,0],['yes','/online-coercion/',false,0],['yes','/schools/',false,1]]){
 let loaded=[],handlers={},elements={},saved;
 const form={querySelector:s=>elements[s]={},addEventListener:(k,h)=>handlers[k]=h};
 const ctx={navigator:{globalPrivacyControl:gpc},window:{},location:{hostname:'kidsbeforeclicks.au',pathname:path,origin:'https://kidsbeforeclicks.au',reload(){}},localStorage:{getItem:()=>choice,setItem:(k,v)=>saved=v},document:{cookie:'_ga=fake',querySelector:()=>form,createElement:()=>({}),head:{appendChild:t=>loaded.push(t.src)}}};
 vm.runInNewContext(src,ctx);
 assert.equal(loaded.length,expected);
 if(expected){
 assert.equal(ctx.window.dataLayer[2][2].page_location,'https://kidsbeforeclicks.au'+path);
 handlers.click({target:elements['[value=no]']});
 assert.equal(saved,'no');assert.equal(ctx.window['ga-disable-G-QF5BVD1ETH'],true);
 }
}
assert(!fs.readFileSync('public/online-coercion/index.html','utf8').includes('measurement.js'));
console.log('Consent, opt-out, privacy signal and sensitive guide tests passed');
