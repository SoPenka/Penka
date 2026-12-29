const dbReady=new Promise((resolve,reject)=>{
  const req=indexedDB.open('penka-live-v1',1);
  req.onupgradeneeded=()=>req.result.createObjectStore('ops',{keyPath:'op'});
  req.onsuccess=()=>resolve(req.result);
  req.onerror=()=>reject(req.error);
});
async function store(method,...args){
  const db=await dbReady;
  return new Promise((resolve,reject)=>{
    const tx=db.transaction('ops',method==='getAll'?'readonly':'readwrite');
    const req=tx.objectStore('ops')[method](...args);
    tx.oncomplete=()=>resolve(req.result);
    tx.onabort=()=>reject(tx.error);
  });
}
async function items(scope){
  return (await store('getAll')).filter(row=>row.scope===scope).sort((a,b)=>a.time-b.time);
}
async function post(action,data){
  return fetch('/api/'+action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
}
async function flush(scope){
  for(const item of await items(scope)){
    if(item.conflict)continue;
    const r=await post('edit',item);
    if(r.ok)await store('delete',item.op);
    else if(r.status===409){
      let problem={};
      try{problem=await r.json()}catch{}
      await store('put',{...item,conflict:true,remote:problem.value,rev:problem.rev});
    }else if(r.status===403||r.status===401)return false;
    else throw Error('send failed');
  }
  return true;
}
