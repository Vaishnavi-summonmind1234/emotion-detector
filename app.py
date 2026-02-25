from fastapi import FastAPI
from route.emotionroute import router as emotion_router

app=FastAPI()
# @app.get('/home')
# def home():
#     return {"message":"working"}
# @app.get('/home2')
# def home():
#     return {"message":"working2"}
app.include_router(emotion_router)

