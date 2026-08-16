from aiortc import RTCPeerConnection, RTCSessionDescription
from backend.webrtc.media import DummyVideoTrack


async def create_peer_connection(offer_sdp: str, offer_type: str):
    pc = RTCPeerConnection()
    pc.addTrack(DummyVideoTrack())

    offer = RTCSessionDescription(sdp=offer_sdp, type=offer_type)
    await pc.setRemoteDescription(offer)

    answer = await pc.createAnswer()
    await pc.setLocalDescription(answer)

    return pc, pc.localDescription