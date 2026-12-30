const assert = require('node:assert/strict')
const { chromium } = require('playwright')
const check = require('./geometry.cjs')
async function run(){
 const browser=await chromium.launch({executablePath:process.env.PENKA_BROWSER_EXECUTABLE||undefined})
 let passes=0
 try{
  const page=await browser.newPage()
  for(const direction of ['rtl','ltr']){
   await page.setContent(`<html dir="${direction}"><style>
    main{display:flex;gap:12px}button{width:85px;height:40px}
    @media(max-width:639px){main{flex-direction:column}}
    .bad button:nth-child(2){transform:translate(8px,6px)}
    .bad button:last-child{white-space:nowrap;overflow:hidden;width:24px}
   </style><main><button>Save</button><button>ویرایش</button><button>Continue</button></main></html>`)
   for(const width of [320,360,390,639,640,641,768,1024,1440]){
    await page.setViewportSize({width,height:800})
    const row=width>=640, axes=[row?'centerY':'start',row?'gapX':'gapY','width','clip']
    const rules=axes.map(axis=>({selector:'button',axis}))
    assert.deepEqual(await page.evaluate(check,rules),[])
    await page.locator('main').evaluate(el=>el.className='bad')
    const issues=await page.evaluate(check,rules)
    assert.deepEqual([...new Set(issues.map(x=>x.axis))],axes)
    await page.locator('main').evaluate(el=>el.className='')
    passes+=2
   }
  }
  assert.equal((await page.evaluate(check,[{selector:'aside',axis:'top'}]))[0].reason,'missing')
  assert.deepEqual(await page.evaluate(check,[{selector:'aside',axis:'top',maxWidth:400}]),[])
  console.log(passes+' layouts passed, missing and inactive rules verified')
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
