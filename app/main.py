from fastapi import FastAPI
import csv
from pydantic import BaseModel,Field

class menuItem(BaseModel):
    id: int
    name: str = Field(min_length=5)
    price: int
    stock: int


with open("data/menu.csv", newline='', mode='r') as file:
    menu = list(csv.DictReader(file))

app = FastAPI()

@app.get('/')
def root():
    return {"message": "hello world!"}


@app.get('/message/{msg}')
def returnMessage(msg:str):
    return {"message": msg}


@app.get('/menu')
def getMenu():
    return menu


@app.post('/menu')
def addMenu(x:menuItem):
    menu.append(x)
    return {"message": "Menu successfully added!"}


@app.get('/health')
def healthCheck():
    return {"status":"ok"}