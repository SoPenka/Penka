// Synthetic local Node/RTL fixture, not a customer's application.
const assert=require('node:assert/strict');
const http=require('node:http');
const {chromium}=require('playwright');
const server=http.createServer((req,res)=>{
 if(req.url==='/admin'){res.writeHead(req.headers.authorization==='Bearer fixture'?200:403); return res.end('admin');}
 res.writeHead(200,{'content-type':'text/html; charset=utf-8'});
 res.end('<!doctype html><html lang="fa" dir="rtl"><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0;padding:16px;font:16px sans-serif}main{max-width:48rem;margin:auto}button{padding:10px}</style><main><h1>پنل آزمایشی</h1><label for="email">ایمیل</label> <input id="email" dir="ltr"><button onclick="document.querySelector(\'#status\').textContent=\'ثبت شد\'">ثبت</button><p id="status" role="status"></p></main></html>');
});
(async()=>{
 let browser; await new Promise(r=>server.listen(0,'127.0.0.1',r));
 try{
 const url='http://127.0.0.1:'+server.address().port;
 assert.equal((await fetch(url+'/admin')).status,403);
 assert.equal((await fetch(url+'/admin',{headers:{authorization:'Bearer fixture'}})).status,200);
 console.log('Node access checks passed');
 if(process.argv.includes('--node-only'))return;
 browser=await chromium.launch({...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{}),headless:true});
 for(const width of [360,768,1440]){
   const page=await browser.newPage({viewport:{width,height:800}});
   await page.goto(url);
   assert.equal(await page.locator('html').getAttribute('dir'),'rtl');
   assert.equal(await page.locator('#email').getAttribute('dir'),'ltr');
   await page.getByLabel('ایمیل').fill('qa@example.com');
   await page.getByRole('button',{name:'ثبت'}).click();
   assert.equal(await page.getByRole('status').textContent(),'ثبت شد');
   assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   await page.close();
 }
 console.log('Node access checks and RTL browser fixture passed at 360/768/1440');
 }finally{if(browser)await browser.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
