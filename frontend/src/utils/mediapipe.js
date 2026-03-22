// Process MediaPipe landmarks and flatten to array
export const processLandmarks = (multiHandLandmarks) => {
  if (!multiHandLandmarks || multiHandLandmarks.length === 0) {
    return new Array(258).fill(0); // 21 landmarks * 3 coordinates * 2 hands + padding
  }

  const flattened = [];

  // Process up to 2 hands
  for (let handIndex = 0; handIndex < Math.min(multiHandLandmarks.length, 2); handIndex++) {
    const landmarks = multiHandLandmarks[handIndex];
    for (const landmark of landmarks) {
      flattened.push(landmark.x);
      flattened.push(landmark.y);
      flattened.push(landmark.z);
    }
  }

  // Pad to fixed size (42 values per hand * 2 hands = 84, but we use 258 for consistency)
  while (flattened.length < 258) {
    flattened.push(0);
  }

  return flattened.slice(0, 258);
};

// Normalize landmarks relative to hand position
export const normalizeLandmarks = (landmarks) => {
  if (!landmarks || landmarks.length === 0) return landmarks;

  // Find min/max for normalization
  let minX = Infinity, maxX = -Infinity;
  let minY = Infinity, maxY = -Infinity;
  let minZ = Infinity, maxZ = -Infinity;

  for (let i = 0; i < landmarks.length; i += 3) {
    minX = Math.min(minX, landmarks[i]);
    maxX = Math.max(maxX, landmarks[i]);
    minY = Math.min(minY, landmarks[i + 1]);
    maxY = Math.max(maxY, landmarks[i + 1]);
    minZ = Math.min(minZ, landmarks[i + 2]);
    maxZ = Math.max(maxZ, landmarks[i + 2]);
  }

  const normalized = [];
  for (let i = 0; i < landmarks.length; i += 3) {
    normalized.push((landmarks[i] - minX) / (maxX - minX || 1));
    normalized.push((landmarks[i + 1] - minY) / (maxY - minY || 1));
    normalized.push((landmarks[i + 2] - minZ) / (maxZ - minZ || 1));
  }

  return normalized;
};