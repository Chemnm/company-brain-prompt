const {chromium}=require('playwright'),assert=require('assert');
(async()=>{let b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--disable-crashpad','--disable-breakpad']});try{
let p=await b.newPage();await p.goto(require('url').pathToFileURL(process.cwd()+'/Edit Suite.html').href);
for(let width of [360,1360]){
await p.setViewportSize({width,height:800})
for(let button of await p.locator('nav button').all()){await button.click();assert(await p.locator('article').count());assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))}
await p.fill('input','Who owns the music rights?');assert((await p.locator('article').first().innerText()).includes('Lucie'));await p.click('#ask');assert((await p.locator('textarea').inputValue()).includes('Grain & Co.md'));console.log(width,'OK')}
}finally{await b.close()}})()
