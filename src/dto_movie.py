from pydantic import BaseModel


class MovieResponse(BaseModel):
    id: int
    title: str
    overview: str
    release_date: str
    vote_average: float

