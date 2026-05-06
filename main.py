from fastapi import FastAPI, Body, Path, Query
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse
from pydantic import BaseModel, Field
from typing import Optional, List
import datetime

app = FastAPI()

class Movie(BaseModel):
    id: Optional[int] = None
    title: str
    overview: str
    year: int
    rating: float
    category: str

# gt greater than - valores mayores a
# ge greater than or equal - valores mayores o iguales a
# lt less than - valores menores a
# le less than or equal - valores menores o iguales a


class MovieCreate(BaseModel):
    id: int
    title: str = Field(min_length=5, max_length=15, default="Mi pelicula")
    overview: str = Field(min_length=15, max_length=50, default="Una pelicula que trata sobre...")
    year: int = Field(le=datetime.date.today().year, ge=1900, defult=2023)
    rating: float = Field(ge=0, le=10, default=10)
    category: str = Field(min_length=4, max_length=20, default="Acción")

    model_config = {
        'json_schema_extra': {
            'example': {
                'id': 3,
                'title': "El señor de los anillos",
                'overview': "Una aventura épica en la Tierra Media, donde un grupo de héroes se embarca en una misión para destruir un poderoso anillo.",
                'year': 2001,
                'rating': 8.8,
                'category': "Fantasía"
            }
        }
    }

class MovieUpdate(BaseModel):
    title: str
    overview: str
    year: int
    rating: float
    category: str

movies: List[Movie] = []

@app.get('/', tags=["Home"])
def home():

    return "Hola mundo"

@app.get('/movies', tags=["Movies"])
def get_movies() -> List[Movie]:
    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content)

@app.get('/movies/{id}', tags=["Movies"])
def get_movie(id: int = Path(gt=0)) -> Movie | dict:
    for movie in movies:
        if movie.id == id:
            return JSONResponse(content=movie.model_dump())
    return JSONResponse(content={})

@app.get('/movies/', tags=["Movies"])
def get_movie_by_category(category: str = Query(min_length=5, max_length=20)) -> Movie:
    for movie in movies:
        if movie.category == category:

            return JSONResponse(content=movie.model_dump())
        
    return JSONResponse(content={})

@app.post('/movies', tags=["Movies"])
def create_movie(movie: MovieCreate) -> List[Movie]:
    movies.append(movie)

    content = [movie.model_dump() for movie in movies]

    return JSONResponse(content=content)

@app.put('/movies/{id}', tags=["Movies"])
def update_movie(id: int, movie: MovieUpdate) -> List[Movie]:
    for item in movies:
        if item.id == id:
            item.title = movie.title
            item.overview = movie.overview
            item.year = movie.year
            item.rating = movie.rating
            item.category = movie.category
        
        content = [movie.model_dump() for movie in movies]

    return JSONResponse(content=content)

@app.delete('/movies/{id}', tags=["Movies"])
def delete_movie(id: int) -> List[Movie]:
    for movie in movies:
        if movie.id == id:
            movies.remove(movie)
        
    content = [movie.model_dump() for movie in movies]

    return JSONResponse(content=content)