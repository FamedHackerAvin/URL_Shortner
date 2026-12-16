from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from utils import code_generator
from schemas import code_url, url_code, URLs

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
async def shortener(url: URLs):
    long_url = str(url.url)
    if long_url not in url_code:
        code = code_generator()
        while code in code_url:
            code = code_generator()
        code_url[code] = long_url
        url_code[long_url] = code
    else:
        code = url_code[long_url]
    return {"code": f"{BASE_URL}/{code}"}


@app.get("/{code}", response_class=RedirectResponse)
async def retcode(code: str):
    if code not in code_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=code_url[code])
