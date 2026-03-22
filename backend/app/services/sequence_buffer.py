from collections import deque
import numpy as np
from app.core.config import settings

class SequenceBuffer:
    def __init__(self, max_length=None):
        self.max_length = max_length or settings.sequence_length
        self.buffer = deque(maxlen=self.max_length)

    def add_frame(self, landmarks):
        """Add a frame of landmarks to the buffer"""
        if isinstance(landmarks, list):
            landmarks = np.array(landmarks)
        self.buffer.append(landmarks)

    def get_sequence(self):
        """Get the current sequence as numpy array"""
        if len(self.buffer) < self.max_length:
            # Pad with zeros if not enough frames
            padding_needed = self.max_length - len(self.buffer)
            sequence = list(self.buffer)
            for _ in range(padding_needed):
                sequence.insert(0, np.zeros(258))  # Assuming 258 landmark values
        else:
            sequence = list(self.buffer)

        return np.array(sequence)

    def is_ready(self):
        """Check if we have enough frames for prediction"""
        return len(self.buffer) >= self.max_length

    def clear(self):
        """Clear the buffer"""
        self.buffer.clear()

    def get_length(self):
        """Get current buffer length"""
        return len(self.buffer)