// Exercise a trusted bundled function with a local SpreadsheetApp fixture.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const script=fs.readFileSync(path.join(__dirname,'../assets/audit.gs'),'utf8');
function audit(values){
 const tab={getLastRow:()=>values.length+1,getRange:(r,c,n,w)=>{
   assert.deepEqual([r,c,n,w],[2,1,values.length,1]);
   return {getDisplayValues:()=>values.map(v=>[v])};
 }};
 return vm.runInNewContext(script+'\nauditKeys()', {SpreadsheetApp:{getActiveSheet:()=>tab}}, {timeout:1000});
}
for(const [input,expected] of [[[],[0,0,0]],[['001','002'],[2,0,0]],[['01','1','01',' '],[4,1,1]]]){
 const result=audit(input);
 assert.deepEqual([result.rows,result.blank,result.duplicates],expected);
}
assert.throws(()=>audit(Array(100001)),/Partition/);
console.log('4 sheet fixtures passed');
const range=values=>JSON.parse(vm.runInNewContext(script+'\nPENKAKEYS(values)',{values},{timeout:1000}));
assert.deepEqual(range([[1],[2]]),{rows:2,blank:0,duplicates:0});
assert.deepEqual(range([[' abc '],['abc'],[' '],[0]]),{rows:4,blank:1,duplicates:1});
assert.throws(()=>range([[1,2]]),/one column/);
console.log('3 bounded range fixtures passed');
