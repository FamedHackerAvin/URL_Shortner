from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from utils import code_generator
from db import fetchcode, fetchurl, insert
import psycopg
from pydantic import BaseModel, HttpUrl


class URLs(BaseModel):
    url: HttpUrl


app = FastAPI()
BASE_URL = "http://127.0.0.1:8000"


@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>URL Shortner Project by Avin Prakash</title>
        </head>
        <body>
            <h1>They say we all have to begin from somewhere</h1>
            <a href="/docs">Go to API Docs</a>
        </body>
    </html>
    """


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/shorten")
def shortener(url: URLs):
    long_url = str(url.url)
    if fetchcode(long_url) is None:
        for _ in range(5):
            try:
                code = code_generator()
                insert(code=code, url=long_url)
                break
            except psycopg.errors.UniqueViolation:
                continue
        else:
            raise HTTPException(
                status_code=503, detail="Couldn't generate code in 5 tries"
            )
    else:
        code = fetchcode(long_url)
    return {"short_url": f"{BASE_URL}/{code}"}


@app.get("/{code}", response_class=RedirectResponse)
def retcode(code: str):
    url = fetchurl(code)
    if url is None:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=url)
