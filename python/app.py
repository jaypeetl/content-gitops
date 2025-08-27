from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Sample data representing deployments/pods with status
SAMPLE_DATA = [
    {"id": 1, "name": "flux-controller", "namespace": "flux", "status": "running", "healthy": True, "created": "2023-01-01T10:00:00Z"},
    {"id": 2, "name": "nginx-deployment", "namespace": "default", "status": "running", "healthy": True, "created": "2023-01-01T10:05:00Z"},
    {"id": 3, "name": "api-service", "namespace": "production", "status": "failed", "healthy": False, "created": "2023-01-01T10:10:00Z"},
    {"id": 4, "name": "database", "namespace": "production", "status": "running", "healthy": True, "created": "2023-01-01T10:15:00Z"},
    {"id": 5, "name": "frontend", "namespace": "qa", "status": "pending", "healthy": False, "created": "2023-01-01T10:20:00Z"},
    {"id": 6, "name": "backend", "namespace": "qa", "status": "running", "healthy": True, "created": "2023-01-01T10:25:00Z"},
    {"id": 7, "name": "monitoring", "namespace": "default", "status": "running", "healthy": True, "created": "2023-01-01T10:30:00Z"},
    {"id": 8, "name": "logging", "namespace": "default", "status": "running", "healthy": True, "created": "2023-01-01T10:35:00Z"},
]

@app.route("/")
def hello():
    return "Hello World! Visit <a href='/map'>/map</a> to see the NTH map with green rows."

@app.route("/map")
def map_view():
    return render_template('map.html')

@app.route("/api/data")
def get_data():
    nth = request.args.get('nth', default=1, type=int)
    show_green_only = request.args.get('green_only', default='false').lower() == 'true'
    
    # Get every NTH item (1-indexed)
    if nth > 1:
        nth_data = [item for i, item in enumerate(SAMPLE_DATA) if (i + 1) % nth == 0]
    else:
        nth_data = SAMPLE_DATA
    
    # Mark items as green (healthy and running)
    for item in nth_data:
        item['is_green'] = item['healthy'] and item['status'] == 'running'
    
    # Filter to show only green rows if requested
    if show_green_only:
        nth_data = [item for item in nth_data if item['is_green']]
    
    return jsonify(nth_data)

@app.route("/api/query/green")
def query_green_rows():
    """Query that shows rows that show up in green on the NTH map"""
    nth = request.args.get('nth', default=1, type=int)
    
    # Get every NTH item
    if nth > 1:
        nth_data = [item for i, item in enumerate(SAMPLE_DATA) if (i + 1) % nth == 0]
    else:
        nth_data = SAMPLE_DATA
    
    # Filter to only green rows (healthy and running)
    green_rows = [item for item in nth_data if item['healthy'] and item['status'] == 'running']
    
    # Add metadata about the query
    result = {
        "query_description": f"Rows that show up in green on the NTH map (N={nth})",
        "total_items": len(SAMPLE_DATA),
        "nth_items": len(nth_data),
        "green_rows_count": len(green_rows),
        "green_rows": green_rows
    }
    
    return jsonify(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000)
