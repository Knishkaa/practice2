from fastapi import FastAPI
app =FastAPI()
@app.get("/hello")
async def hello():
    return {"message": "Hello, World!"}
@app.get("/greet/{name}")
async def greet(name: str):
    return {"greeting": f"Hello, {name}"}
@app.get("/add")
async def add(a: int, b: int):
    return {"sum": a + b}