import numpy as np
from app.core.logger import logger

def normalize_landmarks(landmarks):
    """Normalize landmark coordinates"""
    if not landmarks or len(landmarks) == 0:
        return landmarks

    landmarks_array = np.array(landmarks)

    # Reshape to (num_points, 3) for x, y, z coordinates
    num_points = len(landmarks) // 3
    reshaped = landmarks_array.reshape(num_points, 3)

    # Normalize each coordinate separately
    for i in range(3):
        coord_values = reshaped[:, i]
        min_val = np.min(coord_values)
        max_val = np.max(coord_values)
        if max_val > min_val:
            reshaped[:, i] = (coord_values - min_val) / (max_val - min_val)

    return reshaped.flatten()

def smooth_sequence(sequence, window_size=5):
    """Apply smoothing to landmark sequence"""
    if len(sequence) < window_size:
        return sequence

    smoothed = []
    for i in range(len(sequence)):
        start = max(0, i - window_size // 2)
        end = min(len(sequence), i + window_size // 2 + 1)
        window = sequence[start:end]
        smoothed.append(np.mean(window, axis=0))

    return np.array(smoothed)

def validate_landmarks(landmarks):
    """Validate landmark data"""
    if not isinstance(landmarks, (list, np.ndarray)):
        logger.warning("Landmarks is not a list or array")
        return False

    if len(landmarks) == 0:
        logger.warning("Empty landmarks")
        return False

    # Check for NaN or infinite values
    landmarks_array = np.array(landmarks)
    if np.any(np.isnan(landmarks_array)) or np.any(np.isinf(landmarks_array)):
        logger.warning("Landmarks contain NaN or infinite values")
        return False

    return True