from fastapi import APIRouter, HTTPException
from neomodel.sync_.database import db

router = APIRouter(prefix="/analytics", tags=["Graph Theory"])

@router.get("/actor-cliques", summary="Find a 3-Clique of Actors")
def find_actor_cliques():
    query = """
    MATCH (a1:Actor)-[:ACTED_IN]->(m1:Movie)<-[:ACTED_IN]-(a2:Actor),
          (a2)-[:ACTED_IN]->(m2:Movie)<-[:ACTED_IN]-(a3:Actor),
          (a3)-[:ACTED_IN]->(m3:Movie)<-[:ACTED_IN]-(a1:Actor)
    WHERE id(a1) < id(a2) AND id(a2) < id(a3)
    RETURN a1.name AS Actor1, a2.name AS Actor2, a3.name AS Actor3
    LIMIT 10
    """
    results, _ = db.cypher_query(query)
    cliques = [{"actor_1": r[0], "actor_2": r[1], "actor_3": r[2]} for r in results]
    return {"message": f"Found {len(cliques)} cliques.", "cliques": cliques}

@router.get("/recommendations/{movie_title}", summary="Movie Recommendations")
def get_recommendations(movie_title: str):
    query = """
    MATCH (m:Movie {title: $title})
    OPTIONAL MATCH (m)-[:IN_GENRE]->(g:Genre)<-[:IN_GENRE]-(rec:Movie)
    OPTIONAL MATCH (m)<-[:DIRECTED]-(d:Director)-[:DIRECTED]->(rec)
    WITH rec, count(DISTINCT g) AS shared_genres, count(DISTINCT d) AS shared_directors
    WHERE rec IS NOT NULL
    RETURN rec.title, (shared_genres + shared_directors) AS score
    ORDER BY score DESC
    LIMIT 5
    """
    results, _ = db.cypher_query(query, {"title": movie_title})
    recommendations = [{"movie": r[0], "relevancy_score": r[1]} for r in results]
    return {"target_movie": movie_title, "recommendations": recommendations}