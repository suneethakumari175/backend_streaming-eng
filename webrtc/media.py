from aiortc import VideoStreamTrack
import av
import cv2
import numpy as np


class DummyVideoTrack(VideoStreamTrack):
    """Placeholder video source — will be replaced by the real AI-processed
    frames from the decode/inference pipeline later."""

    def __init__(self, source=0):
        super().__init__()
        self.cap = cv2.VideoCapture(source, cv2.CAP_DSHOW)
        if not self.cap.isOpened():
            print(f"[media.py] ERROR: Could not open video source: {source}")
        else:
            print(f"[media.py] Camera opened successfully: {source}")

    async def recv(self):
        pts, time_base = await self.next_timestamp()
        ret, frame = self.cap.read()

        if not ret:
            print("[media.py] WARNING: Failed to read frame from camera")
            frame = np.zeros((480, 640, 3), dtype="uint8")

        video_frame = av.VideoFrame.from_ndarray(frame, format="bgr24")
        video_frame.pts = pts
        video_frame.time_base = time_base
        return video_frame

    def stop(self):
        """Release the webcam hardware when the stream ends."""
        super().stop()
        if self.cap.isOpened():
            self.cap.release()
            print("[media.py] Camera released")