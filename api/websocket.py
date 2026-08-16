import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from backend.services.stream_service import start_stream, stop_stream
from backend.services.websocket_service import register_socket, unregister_socket
from backend.utils.helper import log

router = APIRouter()


@router.websocket("/ws/signal")
async def signaling_endpoint(websocket: WebSocket):
    await websocket.accept()
    register_socket(websocket)
    pc = None

    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)

            if message.get("type") == "offer":
                pc, answer = await start_stream(message["sdp"], message["type"])
                await websocket.send_text(json.dumps({
                    "type": answer.type,
                    "sdp": answer.sdp
                }))

            elif message.get("type") == "close":
                # Client explicitly asked to stop the stream
                log("Client requested close")
                await stop_stream(pc)
                pc = None

    except WebSocketDisconnect:
        log("Client disconnected")
    finally:
        # Always clean up, whether the client closed politely or just dropped
        await stop_stream(pc)
        unregister_socket(websocket)