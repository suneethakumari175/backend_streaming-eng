"""
Central configuration for the VisionEdge backend.
Keeping these in one place makes it easy to swap the dummy video
source for the real GPU pipeline output later.
"""

HOST = "127.0.0.1"
PORT = 8000

# Video source for DummyVideoTrack — webcam index for now.
# Will later be replaced by the real decode/inference pipeline output.
VIDEO_SOURCE = 0

WEBSOCKET_SIGNAL_PATH = "/ws/signal"