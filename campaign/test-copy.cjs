const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const src = fs.readFileSync('public/activities.js','utf8');
const element = () => ({
  after(next){this.next=next}, setAttribute(){}, addEventListener(k,f){this[k]=f},
  focus(){this.focused=true}, select(){this.selection=this.value}, remove(){this.removed=true}
});
(async () => {
  const quotes = ['First reply','Different reply'].map(innerText => ({...element(),innerText}));
  const document = {querySelector:()=>null,querySelectorAll:()=>quotes,createElement:element};
  const navigator = {};
  vm.runInNewContext(src,{document,navigator,clearTimeout,setTimeout:()=>0});
  for (const quote of quotes) {
    const button=quote.next;
    await button.click();
    const field=button.next;
    assert(field.readOnly && field.focused);
    assert.equal(field.selection,quote.innerText);
    navigator.clipboard={writeText:async()=>{throw Error('denied')}};
    await button.click();
    assert.equal(button.next,field);
    let result;
    navigator.clipboard={writeText:async text=>{result=text}};
    await button.click();
    assert.equal(result,quote.innerText);
    assert(field.removed);
    delete navigator.clipboard;
  }
  console.log('Manual selection, denial and retry passed');
})();
