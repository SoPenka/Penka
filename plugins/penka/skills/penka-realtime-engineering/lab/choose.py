"""Offline advisory transport selection. Explicit platform constraints come first."""
import argparse,json
def choose(workload,platform,duplex=False,sockets=True):
    wake='platform push and foreground resume' if platform=='mobile' else 'resume by cursor'
    if workload=='media':return dict(primary='WebRTC',requires='authenticated signaling and tested TURN relay',wake=wake)
    if workload=='sensor':return dict(primary='MQTT',requires='broker, per-device ACL and expiry',wake='resume session')
    if workload=='events' and platform=='backend':return dict(primary='durable stream',requires='transactional outbox and consumer checkpoints',wake=wake)
    if platform=='backend':return dict(primary='gRPC streaming',requires='HTTP/2 and compatible peers',wake=wake)
    if sockets and (duplex or workload in ('collaboration','game')):
        return dict(primary='WebSocket',fallback='SSE with HTTP commands',wake=wake)
    return dict(primary='SSE with HTTP commands',requires='disable response buffering',wake=wake)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('workload',choices=['media','sensor','events','dashboard','collaboration','game','jobs'])
    p.add_argument('platform',choices=['web','mobile','desktop','backend'])
    p.add_argument('--duplex',action='store_true')
    p.add_argument('--no-sockets',action='store_true')
    a=p.parse_args()
    print(json.dumps(choose(a.workload,a.platform,a.duplex,not a.no_sockets)))
