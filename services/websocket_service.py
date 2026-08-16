"""
Helpers for managing WebSocket connection state.
Currently thin since VisionEdge uses one WebSocket per client for
signaling, but kept separate so connection-tracking logic has a
clear home as the project grows.
"""

from backend.utils.helper import log

active_sockets = set()


def register_socket(websocket):
    active_sockets.add(websocket)
    log(f"WebSocket registered. Active sockets: {len(active_sockets)}")


def unregister_socket(websocket):
    active_sockets.discard(websocket)
    log(f"WebSocket unregistered. Active sockets: {len(active_sockets)}")