const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('public/index.html','utf8');
assert(!html.includes('<iframe'));
assert(!/src="https?:/.test(html));
assert(html.includes('id="play-ella" href="https://www.youtube.com/watch?v=F4WZ_k0vUDM"'));
const element = () => ({addEventListener(event, fn){this[event]=fn},focus(){this.focused=true; document.activeElement=this}});
const play=element(),close=element();
let frame;
let scrolls=0;
const screen={closest:()=>({scrollIntoView(opts){assert.equal(opts.block,'start');scrolls++}}),querySelector:()=>frame,append(el){frame=el;el.isConnected=true}};
const document={
 querySelector:key=>({'#screen':screen,'#play-ella':play,'#close-player':close})[key],
 createElement(tag){assert.equal(tag,'iframe');return {...element(),remove(){frame=null}}}
};
vm.runInNewContext(fs.readFileSync('public/film.js','utf8'),{document,requestAnimationFrame:fn=>fn()});
assert(!frame);
for(let n=0;n<2;n++){
 play.click({preventDefault(){}});
 assert.equal(new URL(frame.src).hostname,'www.youtube-nocookie.com');
 assert.equal(new URL(frame.src).pathname,'/embed/F4WZ_k0vUDM');
 assert(frame.allowFullscreen && document.activeElement===close && play.hidden && !close.hidden);
 assert.equal(scrolls,n+1);
 assert.equal(frame.referrerPolicy,'origin');
 close.click();
 assert(!frame && close.hidden && !play.hidden && play.focused);
}
console.log('Film opt-in, embed URL, close, focus and replay passed');
