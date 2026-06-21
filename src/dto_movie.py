from pydantic import BaseModel


class MovieResponse(BaseModel):
    id: int
    title: str
    release_date: str


