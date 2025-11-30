from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from tensorflow import keras
import uvicorn
import time
import numpy
from PIL import Image
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

model = keras.models.load_model(os.path.join(os.path.dirname(__file__), 'handwriting.keras'), compile=False)

app = FastAPI()

allYour64BasesAreBelongToUs = "R2R2ZENCMGFHVWdaZmFoZ3JlcHFhQUYzLi4uIGp1c3Qga2lkZGluZywgWW91IHNvbHZlZCB0aGUgZmlyc3QgcHV6emxlLiBOZXh0IHVwOiBjbG9uZSBhIGdpdCByZXBvc2l0b3J5IGF2YWlsYWJsZSBhdCBodHRwOi8vOTQuMjM3LjQ5LjIwMDo4ODg4L2dpdC90ZWNodGVzdF9qb3VybmV5LmdpdC4gWW91J2xsIG5lZWQgYSB1c2VybmFtZSBhbmQgYSBwYXNzd29yZC4gVHJ5ICdjb3NtaWMnIGFuZCAnNHYzbmczcicuIFNlZSB5b3UgdGhlcmUK"

@app.get('/')
async def getHome():
    return FileResponse('index.html')

def convertImage(dst):
    pic = numpy.asarray(Image.open(dst).convert('L').resize((28, 28)), float)
    return pic

@app.post('/images')
async def readImage(req: Request):
    # save uploaded file
    content = await req.body()
    dst = str(time.time())+'.png'
    fo = open(dst, 'wb')
    fo.write(content)
    fo.close()

    # convert image
    pic = convertImage(dst)

    # transform image
    pic = numpy.expand_dims(pic, axis=0)
    pic = (pic/255)-0.5
    pic = numpy.expand_dims(pic, axis=3)

    # predict image
    predictions = model.predict(pic)
    label = numpy.argmax(predictions)

    # delete image
    os.remove(dst)
    return str(label)

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8080)
