const {chromium}=require('playwright'),assert=require('node:assert/strict');
const path=require('node:path'),{pathToFileURL}=require('node:url');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.PENKA_CHROMIUM||undefined});
 try{
  const page=await browser.newPage({reducedMotion:'reduce'}),errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.resolve(__dirname,'../assets/index.html')).href);
  let checks=0;
  for(const width of [320,360,768,1440]){
   await page.setViewportSize({width,height:900});
   for(const look of await page.locator('#look option').evaluateAll(nodes=>nodes.map(n=>n.value))){
    await page.selectOption('#look',look);
    for(let i=0;i<4;i++){
     await page.locator(i%2?'#theme':'#direction').evaluate(el=>el.click());
     const result=await page.evaluate(()=>{
      const doc=document.documentElement;
      const rects=[...document.querySelectorAll('.card')].map(e=>e.getBoundingClientRect());
      const collision=rects.some((a,i)=>rects.slice(i+1).some(b=>a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top));
      return [doc.scrollWidth<=doc.clientWidth,!collision,document.querySelector('#source').value.includes('data-look="'+doc.dataset.look+'"'),rects.length];
     });
     assert.ok(result.slice(0,3).every(Boolean)&&result[3]>=10,JSON.stringify({width,look,i,result}));
     checks++;
    }
   }
  }
  const download=page.waitForEvent('download',{timeout:5000});
  await page.click('#tokens');
  assert.match(require('node:fs').readFileSync(await (await download).path(),'utf8'),/--accent: #[a-f0-9]+;/i);
  assert.deepEqual(errors,[]);console.log(checks,'layouts and CSS export passed');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
