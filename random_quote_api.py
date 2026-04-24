from fastapi import FastAPI
import random
import json

app = FastAPI()
# Load JSON data
with open("Author Data.json", "r") as file:
    quotes = json.load(file)

@app.get("/")
def home():
    return {"message": "Welcome to Random Quote API"}

@app.get("/quote")
def get_random_quote():
    return random.choice(quotes)

@app.get("/quote/{author}")
def get_quote_by_author(author: str):
    result = [q for q in quotes if author.lower() in q["author"].lower()]
    if result:
        return random.choice(result)
    return {"error": "Author not found"}