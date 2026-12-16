from pydantic import BaseModel, HttpUrl

code_url = {}
url_code = {}


class URLs(BaseModel):
    url: HttpUrl
