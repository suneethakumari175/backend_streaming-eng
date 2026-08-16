"""
Small shared helper utilities used across the backend.
"""

import datetime


def log(message: str, tag: str = "INFO"):
    """Lightweight console logger with a timestamp and tag,
    used instead of scattering plain print() calls everywhere."""
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{tag}] {message}")