import runpy
from flask import request
app = runpy.run_path("app.py")["app"]

@app.after_request
def allow_demo_frontend(response):
    if request.headers.get("Origin") == "https://washing-machine-frontend-render.onrender.com":
        response.headers["Access-Control-Allow-Origin"] = "https://washing-machine-frontend-render.onrender.com"
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        response.headers["Vary"] = "Origin"
    return response
