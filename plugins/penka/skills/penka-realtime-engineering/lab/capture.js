// Invoke only from a user click. Pass an already negotiated, authorized video sender.
async function shareDisplay(sender,onStop=()=>{}){
  if(!navigator.mediaDevices?.getDisplayMedia)throw Error('Display capture unavailable');
  if(!sender||typeof sender.replaceTrack!=='function')throw Error('Missing authorized sender');
  const previous=sender.track;
  const stream=await navigator.mediaDevices.getDisplayMedia({video:true,audio:false});
  let done=false;
  async function stop(){
    if(done)return;
    done=true;
    stream.getTracks().forEach(t=>t.stop());
    try{if(sender.track===screen)await sender.replaceTrack(previous?.readyState==='live'?previous:null)}
    finally{onStop()}
  }
  const screen=stream.getVideoTracks()[0];
  try{
    if(!screen)throw Error('No video track');
    await sender.replaceTrack(screen);
    screen.addEventListener('ended',()=>stop().catch(()=>{}),{once:true});
    if(screen.readyState==='ended')await stop();
    return stop;
  }catch(error){await stop();throw error}
}
