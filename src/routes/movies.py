from fastapi import APIRouter, HTTPException
from neomodel.sync_.database import db
from src.models import Movie, Genre, Director, Actor, User
from src.schemas import MovieCreate, MovieUpdate

# Use APIRouter instead of app
router = APIRouter(prefix="/movies", tags=["Movies"])

@router.post("/", summary="Create a Movie")
def create_movie(data: MovieCreate):
    movie = Movie.get_or_create({"title": data.title})[0]      # type: ignore
    genre = Genre.get_or_create({"name": data.genre})[0]       # type: ignore
    director = Director.get_or_create({"name": data.director})[0] # type: ignore
    actor = Actor.get_or_create({"name": data.actor})[0]       # type: ignore
    user = User.get_or_create({"name": data.user_name})[0]     # type: ignore

    if not movie.genre.is_connected(genre): movie.genre.connect(genre)
    if not movie.directors.is_connected(director): movie.directors.connect(director)
    if not movie.actors.is_connected(actor): movie.actors.connect(actor)
    if not user.rated_movies.is_connected(movie): 
        user.rated_movies.connect(movie, {'score': data.rating})

    return {"message": f"Movie '{data.title}' created successfully."}

@router.get("/{title}", summary="Read a single Movie")
def get_movie(title: str):
    movie = Movie.nodes.get_or_none(title=title)
    if not movie: raise HTTPException(status_code=404, detail="Not found")
    return {
        "title": movie.title,
        "directors": [d.name for d in movie.directors.all()],
        "actors": [a.name for a in movie.actors.all()],
        "genres": [g.name for g in movie.genre.all()]
    }

@router.get("/", summary="List all Movies")
def list_movies():
    movies = Movie.nodes.all()
    return {"movies": [m.title for m in movies]}

@router.put("/{title}", summary="Update a Movie")
def update_movie(title: str, data: MovieUpdate):
    movie = Movie.nodes.get_or_none(title=title)
    if not movie: raise HTTPException(status_code=404, detail="Not found")
    if data.new_title:
        movie.title = data.new_title
        movie.save() 
    if data.new_actor:
        actor = Actor.get_or_create({"name": data.new_actor})[0] # type: ignore
        if not movie.actors.is_connected(actor): movie.actors.connect(actor)
    return {"message": "Movie updated successfully."}

@router.delete("/{title}", summary="Delete a Movie")
def delete_movie(title: str):
    query = """
    MATCH (m:Movie {title: $title})
    DETACH DELETE m
    WITH count(m) as deleted_count
    MATCH (n) WHERE NOT (n)--()
    DELETE n
    """
    db.cypher_query(query, {"title": title})
    return {"message": f"Movie '{title}' deleted safely!"}