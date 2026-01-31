# src/camera.py
import cv2
from threading import Thread
from config import settings

class ThreadedCamera:
    """
    A threaded interface to the webcam to prevent I/O blocking.
    Continuously reads frames from the camera in a background thread.
    """
    def __init__(self, src=0):
        self.stream = cv2.VideoCapture(src)
        
        # Configure resolution
        self.stream.set(cv2.CAP_PROP_FRAME_WIDTH, settings.FRAME_WIDTH)
        self.stream.set(cv2.CAP_PROP_FRAME_HEIGHT, settings.FRAME_HEIGHT)
        
        # Read the first frame to verify connection
        (self.grabbed, self.frame) = self.stream.read()
        
        if not self.grabbed:
            raise IOError(f"Cannot access camera source: {src}")
            
        self.stopped = False

    def start(self):
        """Starts the thread to read frames."""
        # Daemon thread ensures it dies when the main program exits
        t = Thread(target=self.update, args=(), daemon=True)
        t.start()
        return self

    def update(self):
        """
        The loop executed by the background thread.
        Keeps the self.frame variable updated with the latest I/O data.
        """
        while True:
            if self.stopped:
                self.stream.release()
                return

            # Read next frame
            (grabbed, frame) = self.stream.read()
            
            if grabbed:
                self.frame = frame
            else:
                # If reading from a video file, we might reach the end
                self.stopped = True

    def read(self):
        """Returns the most recent frame."""
        return self.frame

    def stop(self):
        """Signals the thread to stop."""
        self.stopped = True