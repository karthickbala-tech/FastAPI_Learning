from fastapi import FastAPI
import httpx
import time
import asyncio

app=FastAPI()

JOKE_URL = "https://official-joke-api.appspot.com/random_joke"


@app.get("/jokes-aync")
def get_jokes_sync():
    start=time.time()
    jokes=[]
    with httpx.Client() as Client:
        for _ in range(10):
            resp=Client.get(JOKE_URL)
            data=resp.json()
            jokes.append(f"{data['setup']} - {data['punchline']}")
        elapsed=time.time()-start
    
    return {
        "mode": "sync",
        "elapsed_time_sec": round(elapsed, 3),
        "jokes": jokes,
    }

@app.get("/jokes-async")
async def get_jokes_async():
    start=time.time()
    

    async with httpx.AsyncClient() as Client: 
        tasks=[Client.get(JOKE_URL) for _ in range(10)]
        response= await asyncio.gather(*tasks)
        jokes=[]
        for i in response:
            data= i.json()
            jokes.append(f"{data['setup']} - {data['punchline']}")
    elapsed = time.time() - start
    return {
        "mode": "async",
        "elapsed_time_sec": round(elapsed, 3),
        "jokes": jokes,
    }