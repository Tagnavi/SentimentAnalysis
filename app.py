from fastapi import FastAPI
import os
from dotenv import load_dotenv

load_dotenv()
openai_key = os.getenv("OPENAI_KEY","")


app=FastAPI()

app.get("/get") #get method- defining the url /get
def basic():
    return "HI"

app.post("/post") #post method - defiing url /post
def take_name(name:str):
    return "Hi "+name

app.post("/check_sentimet")
def check_sentiment():
    return None



