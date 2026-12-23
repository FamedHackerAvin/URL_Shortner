from pydantic import BaseModel, HttpUrl
import os
from dotenv import load_dotenv
import psycopg
from pathlib import Path

load_dotenv()


def fetchcode(url: str):
    db_url = os.environ["DATABASE_URL"]
    with psycopg.connect(db_url) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT code FROM urlcode WHERE url=%s", (url,))
            res = cur.fetchone()
            if res is not None:
                return res[0]
            else:
                return None


def fetchurl(code: str):
    db_url = os.environ["DATABASE_URL"]
    with psycopg.connect(db_url) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT url FROM urlcode WHERE code=%s", (code,))
            res = cur.fetchone()
            if res is not None:
                return res[0]
            else:
                return None


def insert(code: str, url: str):
    db_url = os.environ["DATABASE_URL"]
    with psycopg.connect(db_url) as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO urlcode (code,url) VALUES (%s,%s)", (code, url))


code_url = {}
url_code = {}


class URLs(BaseModel):
    url: HttpUrl
