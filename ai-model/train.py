import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import os
from pathlib import Path

def load_data(data_path):
    """Load sign language dataset"""
    # This is a placeholder - implement based on your actual data format
    # Expected format: CSV with columns for landmarks and label
    if not os.path.exists(data_path):
        print(f"Data file not found: {data_path}")
        return None, None

    df = pd.read_csv(data_path)

    # Extract features and labels
    # Assuming columns 0 to N-2 are landmark features, last column is label
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values

    return X, y

def preprocess_data(X, y, sequence_length=60):
    """Preprocess data for LSTM model"""
    # Encode labels
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    # Reshape X to (samples, sequence_length, features)
    num_samples = len(X) // sequence_length
    num_features = X.shape[1]

    X_reshaped = X[:num_samples * sequence_length].reshape(num_samples, sequence_length, num_features)
    y_reshaped = y_encoded[:num_samples * sequence_length:sequence_length]  # Take one label per sequence

    return X_reshaped, y_reshaped, label_encoder

def create_model(input_shape, num_classes):
    """Create LSTM model for sign language recognition"""
    model = tf.keras.Sequential([
        tf.keras.layers.LSTM(128, return_sequences=True, input_shape=input_shape),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.LSTM(64, return_sequences=True),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.LSTM(32),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(num_classes, activation='softmax')
    ])

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )

    return model

def train_model():
    """Main training function"""
    # Configuration
    data_path = "data/sign_language_data.csv"  # Update with your data path
    model_save_path = "models/lstm_sign_model.h5"
    sequence_length = 60
    test_size = 0.2
    batch_size = 32
    epochs = 100

    # Load data
    print("Loading data...")
    X, y = load_data(data_path)
    if X is None:
        print("No data found. Please prepare your dataset first.")
        return

    # Preprocess data
    print("Preprocessing data...")
    X_processed, y_processed, label_encoder = preprocess_data(X, y, sequence_length)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_processed, y_processed, test_size=test_size, random_state=42
    )

    # Create model
    input_shape = (sequence_length, X_processed.shape[2])
    num_classes = len(np.unique(y_processed))
    model = create_model(input_shape, num_classes)

    print(f"Model input shape: {input_shape}")
    print(f"Number of classes: {num_classes}")

    # Callbacks
    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True
        ),
        tf.keras.callbacks.ModelCheckpoint(
            model_save_path,
            monitor='val_accuracy',
            save_best_only=True,
            mode='max'
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-6
        )
    ]

    # Train model
    print("Training model...")
    history = model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        batch_size=batch_size,
        epochs=epochs,
        callbacks=callbacks
    )

    # Evaluate model
    print("Evaluating model...")
    test_loss, test_accuracy = model.evaluate(X_test, y_test)
    print(f"Test accuracy: {test_accuracy:.4f}")

    # Save label encoder
    np.save("models/label_encoder.npy", label_encoder.classes_)

    print(f"Model saved to {model_save_path}")
    print("Training completed!")

if __name__ == "__main__":
    # Create directories if they don't exist
    os.makedirs("models", exist_ok=True)
    os.makedirs("data", exist_ok=True)

    train_model()