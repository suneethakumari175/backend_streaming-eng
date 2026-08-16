"""
Wraps the WebRTC peer connection logic so backend/api/websocket.py
stays thin — it just calls into this service instead of knowing the
details of aiortc directly.
"""

from backend.webrtc.peer import create_peer_connection
from backend.utils.helper import log

# Keeps track of currently active peer connections so they can be
# closed cleanly (e.g. on server shutdown or client disconnect).
active_connections = set()


async def start_stream(offer_sdp: str, offer_type: str):
    """Creates a new WebRTC peer connection for an incoming offer
    and returns the SDP answer to send back to the client."""
    pc, answer = await create_peer_connection(offer_sdp, offer_type)
    active_connections.add(pc)
    log(f"New stream started. Active connections: {len(active_connections)}")
    return pc, answer


async def stop_stream(pc):
    """Closes a single peer connection and releases its video source."""
    if pc is None:
        return
    await pc.close()
    active_connections.discard(pc)
    log(f"Stream closed. Active connections: {len(active_connections)}")


async def stop_all_streams():
    """Closes every active connection — used on server shutdown."""
    for pc in list(active_connections):
        await pc.close()
    active_connections.clear()
    log("All streams closed.")