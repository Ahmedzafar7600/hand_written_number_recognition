"""
Quick training script: trains a small MNIST subset with tensorflow.keras,
saves model to `api/handwriting.keras`, and verifies loading.
"""
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

# Load MNIST via tf.keras.datasets (no extra pip required)
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Normalize and expand dims
x_train = (x_train / 255.0) - 0.5
x_test = (x_test / 255.0) - 0.5
x_train = np.expand_dims(x_train, axis=-1)
x_test = np.expand_dims(x_test, axis=-1)

# Use a small subset to keep runtime short
n_train = min(2000, x_train.shape[0])
n_val = min(500, x_test.shape[0])

x_train_sub = x_train[:n_train]
y_train_sub = y_train[:n_train]

x_val_sub = x_test[:n_val]
y_val_sub = y_test[:n_val]

# Build the model using tf.keras layers similar to original
model = keras.Sequential([
    layers.Conv2D(8, 3, input_shape=(28, 28, 1), use_bias=False),
    layers.MaxPooling2D(pool_size=2),
    layers.Flatten(),
    layers.Dense(10, activation='softmax'),
])

model.compile(optimizer=keras.optimizers.SGD(learning_rate=0.005),
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

print('Training on', n_train, 'samples; validating on', n_val)
model.fit(x_train_sub, y_train_sub, batch_size=32, epochs=2, validation_data=(x_val_sub, y_val_sub))

# Save model to the same path that the API expects
save_path = 'api/handwriting.keras'
model.save(save_path)
print('Model saved to', save_path)

# Verify load
loaded = keras.models.load_model(save_path, compile=False)
print('Loaded model summary:')
loaded.summary()

# Run a dummy predict
x = np.zeros((1,28,28,1), dtype=np.float32)
preds = loaded.predict(x)
print('predict output shape:', preds.shape)
print('argmax:', int(np.argmax(preds)))
