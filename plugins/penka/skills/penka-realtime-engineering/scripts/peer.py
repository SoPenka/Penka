"""Two local WebRTC data peers, ephemeral in-memory signaling, no STUN or TURN."""
import asyncio
from aiortc import RTCPeerConnection,RTCConfiguration

async def run():
    config=RTCConfiguration(iceServers=[])
    a,b=RTCPeerConnection(config),RTCPeerConnection(config)
    try:
        replies=asyncio.Queue()
        ready=asyncio.Event()
        ch=a.createDataChannel('echo',ordered=True)
        ch.on('open',ready.set)
        ch.on('message',replies.put_nowait)
        @b.on('datachannel')
        def listen(peer):
            peer.on('message',peer.send)
        await a.setLocalDescription(await a.createOffer())
        await b.setRemoteDescription(a.localDescription)
        await b.setLocalDescription(await b.createAnswer())
        await a.setRemoteDescription(b.localDescription)
        await asyncio.wait_for(ready.wait(),10)
        for i in range(20):
            ch.send(str(i))
            if await asyncio.wait_for(replies.get(),2)!=str(i):raise ValueError('order')
        print('20 WebRTC echoes passed')
    finally:
        await asyncio.gather(a.close(),b.close())
if __name__=='__main__':
    import sys
    if sys.argv[1:]==['--loopback']:
        from unittest.mock import patch
        with patch('aioice.ice.get_host_addresses',return_value=['127.0.0.1']):
            asyncio.run(run())
    else:asyncio.run(run())
