import numpy as np
import tensorflow as tf
from app.core.config import settings
from app.core.logger import logger
from app.models.lstm_model import load_model

class SignLanguagePredictor:
    def __init__(self):
        self.model = None
        self.class_names = [
            'hello', 'thank_you', 'please', 'sorry', 'goodbye',
            'yes', 'no', 'help', 'friend', 'family', 'love',
            'eat', 'drink', 'bathroom', 'where', 'me', 'you',
            'want', 'need', 'happy', 'sad'
        ]  # This should match your trained model classes

    async def load_model_async(self):
        """Load the LSTM model asynchronously"""
        if self.model is None:
            try:
                self.model = load_model(settings.model_path)
                logger.info("LSTM model loaded successfully")
            except Exception as e:
                logger.error(f"Failed to load model: {e}")
                raise e

    def predict(self, sequence):
        """Predict sign language from sequence of landmarks"""
        if self.model is None:
            raise ValueError("Model not loaded. Call load_model_async() first.")

        try:
            # Preprocess sequence
            processed_sequence = self._preprocess_sequence(sequence)

            # Make prediction
            predictions = self.model.predict(processed_sequence)
            predicted_class_idx = np.argmax(predictions[0])
            confidence = np.max(predictions[0])

            # Get class name
            predicted_class = self.class_names[predicted_class_idx] if predicted_class_idx < len(self.class_names) else "unknown"

            logger.info(f"Prediction: {predicted_class} (confidence: {confidence:.2f})")

            return [predicted_class]  # Return as list for Gemini processing

        except Exception as e:
            logger.error(f"Prediction error: {e}")
            return ["unknown"]

    def _preprocess_sequence(self, sequence):
        """Preprocess the sequence for model input"""
        # Normalize the sequence
        sequence = sequence.astype(np.float32)

        # Add batch dimension
        sequence = np.expand_dims(sequence, axis=0)

        return sequence