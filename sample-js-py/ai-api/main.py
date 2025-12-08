from typing import Annotated
from fastapi import FastAPI, File
from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager
import tensorflow as tf
import numpy as np
from PIL import Image
from io import BytesIO

serving_model = None
labels = None

def preprocess_image(image):
  image = np.array(image)
  if image.shape[1] > 128 or image.shape[2] > 128:
    image = tf.image.resize_with_pad(image, 128, 128)
  # reshape into shape [batch_size, height, width, num_channels]
  img_reshaped = tf.reshape(image, [1, image.shape[0], image.shape[1], image.shape[2]])
  # Use `convert_image_dtype` to convert to floats in the [0,1] range.
  image = tf.image.convert_image_dtype(img_reshaped, tf.float32)
  return image


@asynccontextmanager
async def lifespan(app: FastAPI):
    global serving_model, labels
    # Load the ML model
    model = tf.saved_model.load("model")
    serving_model = model.signatures["serving_default"]
    with open("ImageNetLabels.txt", "r") as f:
        labels = [line.strip() for line in f.readlines()]
    yield
    # Clean up the ML models and release the resources
    serving_model = None
    labels = None

app = FastAPI(lifespan=lifespan)

app.add_middleware(
      CORSMiddleware,
      allow_origins=["*"],
      allow_credentials=True,  # Allow cookies and other credentials
      allow_methods=["*"],     # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
      allow_headers=["*"],     # Allow all headers
  )

@app.post("/predict")
async def predict(file: Annotated[bytes, File()]):
    # preprocessing the file
    global serving_model, labels
    image = Image.open(BytesIO(file))
    result = serving_model(preprocess_image(image))
    predicted_class = np.argmax(result["logits"].numpy())
    return {
       "prediction": labels[predicted_class],
       "class_id": int(predicted_class),
       "probability": float(tf.nn.softmax(result["logits"])[0][predicted_class])
    }