from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from neomodel.sync_.database import db
from pathlib import Path

router = APIRouter(tags=["Visualization"])

@router.get("/graph-data", summary="Get data for UI")
def get_graph_data():
    node_query = "MATCH (n) RETURN id(n) AS id, labels(n)[0] AS label, n.name AS name, n.title AS title"
    node_results, _ = db.cypher_query(node_query)
    nodes = [{"id": r[0], "label": r[3] if r[3] else r[2], "group": r[1]} for r in node_results]
        
    edge_query = "MATCH (source)-[r]->(target) RETURN id(source), id(target), type(r), id(r), properties(r)"
    edge_results, _ = db.cypher_query(edge_query)
    edges = [{"from": r[0], "to": r[1], "label": r[2], "id": r[3], "props": r[4]} for r in edge_results]
        
    return {"nodes": nodes, "edges": edges}

@router.get("/ui", response_class=HTMLResponse, include_in_schema=False)
def graph_ui():
    # 1. Get the directory where ui.py lives (.../src/routes/)
    current_dir = Path(__file__).parent
    
    # 2. Go up one level (to src/), then into templates/
    html_path = current_dir.parent / "templates" / "graph.html"
    
    # 3. Read and return the file
    return HTMLResponse(content=html_path.read_text(), status_code=200)