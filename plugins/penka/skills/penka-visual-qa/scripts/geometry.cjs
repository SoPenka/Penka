// Serialized by Playwright. No external dependencies or page mutations.
module.exports = function geometry(checks) {
  const issues = []
  const visible = el => {
    const b = el.getBoundingClientRect()
    return b.width && b.height && getComputedStyle(el).visibility === 'visible' &&
      (!el.checkVisibility || el.checkVisibility({checkOpacity:true}))
  }
  for (const [index, rule] of checks.entries()) {
    const {selector, axis, tolerance = 2, minWidth = 0, maxWidth = 100000, minCount = 2} = rule
    if (typeof selector !== 'string' || !selector.trim() ||
        !['start','end','left','right','top','bottom','centerX','centerY','width','height','gapX','gapY','clip'].includes(axis) ||
        ![tolerance,minWidth,maxWidth].every(v=>Number.isFinite(v)&&v>=0) ||
        maxWidth < minWidth || !Number.isInteger(minCount) || minCount < 1) throw Error('Invalid geometry rule '+index)
    if (innerWidth < minWidth || innerWidth > maxWidth) continue
    const nodes = [...document.querySelectorAll(selector)].filter(visible)
    const minimum = axis==='clip'? (rule.minCount??1) : Math.max(minCount,axis.startsWith('gap')?3:2)
    if (nodes.length < minimum) {
      issues.push({index,selector,axis,reason:'missing',count:nodes.length,minimum})
      continue
    }
    const boxes = nodes.map(el=>el.getBoundingClientRect())
    if (axis==='clip') {
      nodes.forEach((el,item)=>{
        const cs=getComputedStyle(el)
        for(const dir of ['X','Y']) {
          const key=dir==='X'?'Width':'Height'
          const excess=el['scroll'+key]-el['client'+key]
          if (el['client'+key] && ['clip','hidden'].includes(cs['overflow'+dir]) && excess>tolerance)
            issues.push({index,selector,axis,item,dir,excess})
        }
      })
      continue
    }
    const rtl=getComputedStyle(nodes[0].parentElement||nodes[0]).direction==='rtl'
    let values
    if (axis.startsWith('gap')) {
      const [a,b]=axis==='gapX'?['left','right']:['top','bottom']
      boxes.sort((x,y)=>x[a]-y[a])
      values=boxes.slice(1).map((box,i)=>box[a]-boxes[i][b])
    } else {
      values=boxes.map(b=>({start:rtl?b.right:b.left,end:rtl?b.left:b.right,
        centerX:b.left+b.width/2,centerY:b.top+b.height/2}[axis]??b[axis]))
    }
    const min=Math.min(...values), spread=Math.max(...values)-min
    if (spread>tolerance || (axis.startsWith('gap') && min < -tolerance))
      issues.push({index,selector,axis,spread,tolerance,values:values.slice(0,20)})
  }
  return issues
}
