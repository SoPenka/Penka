// Browser client. Keep one cursor per signed-in principal and authorized feed.
export function subscribe({url,load,apply,save,status=()=>{}}) {
  const target=new URL(url,location.href);
  if(target.origin!==location.origin || target.username || target.password)throw Error('Use a same-origin path');
  target.protocol=location.protocol==='https:'?'wss:':'ws:';
  let closed=false,socket,timer,attempt=0,tail=Promise.resolve(),count=0;
  async function connect(){
    try{
      await tail;
      if(closed)return;
      const cursor=String(await load()??'0');
      if(!/^\d{1,18}$/.test(cursor))throw Error('Invalid cursor');
      if(closed)return;
      target.searchParams.set('after',cursor);
      const current=socket=new WebSocket(target);
      current.onopen=()=>status('connected');
      current.onmessage=({data})=>{
        if(count>=128){current.onmessage=null;current.close();return}
        count++;
        tail=tail.then(async()=>{
          if(closed)return;
          const event=JSON.parse(data);
          if(!/^\d{1,18}$/.test(event.id))throw Error('Invalid event');
          if(BigInt(event.id)<=BigInt(await load()??0))return;
          await apply(event);
          if(!closed)await save(event.id);
          attempt=0;
        }).catch(()=>{closed=true;current.close();status('apply-failed')}).finally(()=>count--);
      };
      current.onclose=e=>{
        if(closed)return;
        if(e.code===1008){closed=true;status('authorization-required');return}
        status('reconnecting');
        if(attempt>=10){closed=true;status('retry-limit');return}
        timer=setTimeout(connect,Math.min(30000,500*2**attempt++)*(0.5+Math.random()/2));
      };
    }catch{closed=true;status('setup-failed')}
  }
  connect();
  return ()=>{closed=true;clearTimeout(timer);socket?.close()};
}
