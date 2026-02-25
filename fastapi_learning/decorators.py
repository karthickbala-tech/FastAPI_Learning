

from fastapi import FastAPI

app = FastAPI()

def my_cooking(func):
    def wrapper():
        print("Preparing the pizza base...")
        result = func()
        print("Adding extra toppings before serving...")
        return result
    return wrapper


@app.get("/cooking")
@my_cooking
def say_hello():
    return {"message": "Plain pizza is ready"}

