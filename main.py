from fastapi import FastAPI
from routers import about, math, convert
from routers import image

app = FastAPI(title="АПЫшка")

app.include_router(about.router)
app.include_router(image.router)
app.include_router(math.router)
app.include_router(convert.router)

# http://127.0.0.1:8000/docs#/