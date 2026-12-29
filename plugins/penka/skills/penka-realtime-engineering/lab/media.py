"""Loopback ICE discovery fixture, real audio and video transport, no recording."""
import asyncio
from unittest.mock import patch
from aiortc import RTCPeerConnection,RTCConfiguration,VideoStreamTrack,AudioStreamTrack

async def run():
    config=RTCConfiguration(iceServers=[])
    a,b=RTCPeerConnection(config),RTCPeerConnection(config)
    received=[]
    async def consume(track):
        frames=[await track.recv() for _ in range(8)]
        if len(set(f.pts for f in frames))!=8:raise ValueError('frame timing')
        return track.kind
    @b.on('track')
    def got(track):received.append(asyncio.create_task(consume(track)))
    try:
        for track in (VideoStreamTrack(),AudioStreamTrack()):a.addTrack(track)
        await a.setLocalDescription(await a.createOffer())
        await b.setRemoteDescription(a.localDescription)
        await b.setLocalDescription(await b.createAnswer())
        await a.setRemoteDescription(b.localDescription)
        kinds=await asyncio.wait_for(asyncio.gather(*received),12)
        if sorted(kinds)!=['audio','video']:raise RuntimeError('missing media')
        print('8 synthetic audio and 8 video frames received')
    finally:
        await asyncio.gather(a.close(),b.close())
if __name__=='__main__':
    with patch('aioice.ice.get_host_addresses',return_value=['127.0.0.1']):
        asyncio.run(run())
