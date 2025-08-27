# NTH Map Query Feature

## Overview

This document describes the new NTH Map Query feature that has been added to the GitOps course application. This feature provides a query interface that shows rows appearing in green on the NTH map, specifically designed for monitoring GitOps deployment status.

## Functionality

### What is the NTH Map?

The NTH Map is a data visualization interface that displays every Nth item from a dataset of GitOps deployments. For example:
- N=1: Shows all items (1st, 2nd, 3rd, 4th, ...)
- N=2: Shows every 2nd item (2nd, 4th, 6th, 8th, ...)
- N=3: Shows every 3rd item (3rd, 6th, 9th, ...)

### Green Rows Criteria

Rows appear in green when both conditions are met:
1. **Healthy**: The deployment is marked as healthy (`healthy: true`)
2. **Running**: The deployment status is "running" (`status: "running"`)

### API Endpoints

#### 1. Main Query Endpoint
```
GET /api/query/green?nth=<N>
```

**Purpose**: Returns rows that show up in green on the NTH map

**Parameters**:
- `nth` (optional, default=1): The N value for selecting every Nth item

**Response**:
```json
{
  "query_description": "Rows that show up in green on the NTH map (N=2)",
  "total_items": 8,
  "nth_items": 4,
  "green_rows_count": 4,
  "green_rows": [
    {
      "id": 2,
      "name": "nginx-deployment",
      "namespace": "default",
      "status": "running",
      "healthy": true,
      "created": "2023-01-01T10:05:00Z"
    }
    // ... more green rows
  ]
}
```

#### 2. Data API
```
GET /api/data?nth=<N>&green_only=<boolean>
```

**Parameters**:
- `nth` (optional, default=1): The N value for selecting every Nth item
- `green_only` (optional, default=false): If true, returns only green rows

#### 3. Web Interface
```
GET /map
```

Interactive web interface for visualizing the NTH map and querying green rows.

## Usage Examples

### Example 1: Query Green Rows on 2nd Map
```bash
curl "http://localhost:8000/api/query/green?nth=2"
```

This returns deployments that appear at positions 2, 4, 6, 8... and are both healthy and running.

### Example 2: View All Data with N=3
```bash
curl "http://localhost:8000/api/data?nth=3"
```

This returns every 3rd item from the dataset.

### Example 3: View Only Green Rows with N=1
```bash
curl "http://localhost:8000/api/data?nth=1&green_only=true"
```

This returns all healthy and running deployments.

## Web Interface Features

1. **N Value Input**: Set the N value for the NTH map
2. **Load NTH Map**: Display every Nth item
3. **Show Green Only**: Filter to show only green rows
4. **Query Green Rows**: Execute the specific query for green rows on the NTH map
5. **Color Coding**:
   - Green rows: Healthy and running deployments
   - Red rows: Failed deployments
   - Yellow rows: Pending deployments

## Sample Data

The application includes sample deployment data representing typical GitOps scenarios:
- flux-controller (healthy, running)
- nginx-deployment (healthy, running)
- api-service (unhealthy, failed)
- database (healthy, running)
- frontend (unhealthy, pending)
- backend (healthy, running)
- monitoring (healthy, running)
- logging (healthy, running)

## Integration with GitOps Workflow

This feature is designed to help DevOps teams:
1. Monitor deployment health at regular intervals (using NTH sampling)
2. Quickly identify successful deployments (green rows)
3. Track deployment status across different namespaces
4. Provide a visual interface for GitOps status monitoring

## Running the Application

1. Navigate to the python directory:
   ```bash
   cd python/
   ```

2. Install dependencies:
   ```bash
   pip install flask
   ```

3. Start the application:
   ```bash
   python app.py
   ```

4. Access the web interface:
   ```
   http://localhost:8000/map
   ```

5. Use the API directly:
   ```bash
   # Query green rows on every 2nd item
   curl "http://localhost:8000/api/query/green?nth=2"
   ```