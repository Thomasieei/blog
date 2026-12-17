from pathlib import Path
from typing import TypedDict

def graph_transform(value):
    from langgraph.graph import StateGraph, START, END
    class State(TypedDict):
        value:int
    g=StateGraph(State)
    g.add_node("double",lambda s:{"value":s["value"]*2})
    g.add_edge(START,"double")
    g.add_edge("double",END)
    return g.compile().invoke({"value":value})["value"]

def vector_search(path,records,query):
    from qdrant_client import QdrantClient, models
    q=QdrantClient(path=str(path))
    try:
        if not q.collection_exists("omnia"):
            q.create_collection("omnia",vectors_config=models.VectorParams(size=len(query),distance=models.Distance.COSINE))
        if records:
            q.upsert("omnia",[models.PointStruct(id=i,vector=v,payload={"text":t}) for i,v,t in records])
        return [p.payload["text"] for p in q.query_points("omnia",query=query,limit=1).points]
    finally:q.close()

def browser_test(html,selector,output):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch()
        try:
            page=b.new_page()
            page.set_content(html)
            page.locator(selector).click()
            page.screenshot(path=str(output))
            return page.locator(selector).inner_text()
        finally:b.close()
