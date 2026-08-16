"""
Signaling glue between the WebSocket endpoint (backend/api/websocket.py)
and the WebRTC peer connection logic (backend/webrtc/peer.py).

Flow:
1. Browser sends an SDP "offer" over the WebSocket (after its own ICE
   gathering completes, so the offer is "complete").
2. websocket.py passes it to create_peer_connection().
3. The resulting SDP "answer" is sent back over the same WebSocket.
"""