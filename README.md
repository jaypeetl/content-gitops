![la logo](https://user-images.githubusercontent.com/42839573/67322755-818e9400-f4df-11e9-97c1-388bf357353d.png)

### Linux Academy Course Repository
### Hands-On GitOps

This repository is a resource provided for Linux Academy students taking the hands-on GitIOps course.

## New Feature: NTH Map Query

This repository now includes a query interface that shows rows appearing in green on the NTH map. This feature provides:

- **NTH Map Visualization**: View every Nth item from GitOps deployment data
- **Green Row Query**: Query for deployments that are both healthy and running
- **Interactive Web Interface**: Visual interface for exploring deployment status
- **RESTful API**: Programmatic access to query results

### Quick Start

1. Navigate to the Python application:
   ```bash
   cd python/
   ```

2. Install dependencies and run:
   ```bash
   pip install flask
   python app.py
   ```

3. Access the NTH Map interface:
   ```
   http://localhost:8000/map
   ```

4. Query green rows directly:
   ```bash
   # Query green rows on every 2nd item
   curl "http://localhost:8000/api/query/green?nth=2"
   ```

See [docs/NTH_Map_Query.md](docs/NTH_Map_Query.md) for detailed documentation.
