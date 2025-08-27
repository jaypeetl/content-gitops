#!/usr/bin/env python3
"""
Test script for the NTH Map Query functionality.
This script validates that the query for showing rows that appear in green on the NTH map works correctly.
"""

import json
import sys
import os

# Add the parent directory to the path so we can import the app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, SAMPLE_DATA

def test_query_green_rows():
    """Test the main query functionality: rows that show up in green on the NTH map"""
    print("Testing query for green rows on NTH map...")
    
    with app.test_client() as client:
        # Test N=1 (all items)
        response = client.get('/api/query/green?nth=1')
        assert response.status_code == 200
        data = json.loads(response.data)
        
        print(f"N=1 Test:")
        print(f"  - Total items: {data['total_items']}")
        print(f"  - Items in NTH map: {data['nth_items']}")
        print(f"  - Green rows found: {data['green_rows_count']}")
        
        # Count expected green rows (healthy and running)
        expected_green = sum(1 for item in SAMPLE_DATA if item['healthy'] and item['status'] == 'running')
        assert data['green_rows_count'] == expected_green, f"Expected {expected_green} green rows, got {data['green_rows_count']}"
        
        # Test N=2 (every 2nd item)
        response = client.get('/api/query/green?nth=2')
        assert response.status_code == 200
        data = json.loads(response.data)
        
        print(f"N=2 Test:")
        print(f"  - Total items: {data['total_items']}")
        print(f"  - Items in NTH map: {data['nth_items']}")
        print(f"  - Green rows found: {data['green_rows_count']}")
        
        # Manually check every 2nd item for green rows
        nth_items = [item for i, item in enumerate(SAMPLE_DATA) if (i + 1) % 2 == 0]
        expected_green_nth = sum(1 for item in nth_items if item['healthy'] and item['status'] == 'running')
        assert data['green_rows_count'] == expected_green_nth, f"Expected {expected_green_nth} green rows in N=2, got {data['green_rows_count']}"
        
        # Test N=3 (every 3rd item)
        response = client.get('/api/query/green?nth=3')
        assert response.status_code == 200
        data = json.loads(response.data)
        
        print(f"N=3 Test:")
        print(f"  - Total items: {data['total_items']}")
        print(f"  - Items in NTH map: {data['nth_items']}")
        print(f"  - Green rows found: {data['green_rows_count']}")
        
        # Manually check every 3rd item for green rows
        nth_items = [item for i, item in enumerate(SAMPLE_DATA) if (i + 1) % 3 == 0]
        expected_green_nth = sum(1 for item in nth_items if item['healthy'] and item['status'] == 'running')
        assert data['green_rows_count'] == expected_green_nth, f"Expected {expected_green_nth} green rows in N=3, got {data['green_rows_count']}"
        
        print("✅ All NTH map query tests passed!")

def test_data_api():
    """Test the data API endpoint"""
    print("\nTesting data API...")
    
    with app.test_client() as client:
        # Test basic data retrieval
        response = client.get('/api/data')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == len(SAMPLE_DATA), f"Expected {len(SAMPLE_DATA)} items, got {len(data)}"
        
        # Test NTH filtering
        response = client.get('/api/data?nth=2')
        assert response.status_code == 200
        data = json.loads(response.data)
        expected_count = len(SAMPLE_DATA) // 2
        assert len(data) == expected_count, f"Expected {expected_count} items for N=2, got {len(data)}"
        
        # Test green only filtering
        response = client.get('/api/data?green_only=true')
        assert response.status_code == 200
        data = json.loads(response.data)
        green_count = sum(1 for item in SAMPLE_DATA if item['healthy'] and item['status'] == 'running')
        assert len(data) == green_count, f"Expected {green_count} green items, got {len(data)}"
        
        # Test combined filtering (N=2 and green only)
        response = client.get('/api/data?nth=2&green_only=true')
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Verify all returned items are green
        for item in data:
            assert item.get('is_green') or (item['healthy'] and item['status'] == 'running'), f"Item {item['name']} is not green"
        
        print("✅ All data API tests passed!")

def test_web_interface():
    """Test the web interface endpoint"""
    print("\nTesting web interface...")
    
    with app.test_client() as client:
        response = client.get('/map')
        assert response.status_code == 200
        assert b'NTH Map - GitOps Deployment Status' in response.data
        assert b'Query interface showing rows that appear in green on the NTH map' in response.data
        
        response = client.get('/')
        assert response.status_code == 200
        assert b'/map' in response.data
        
        print("✅ Web interface tests passed!")

def verify_sample_data():
    """Verify the sample data has the expected mix of green and non-green rows"""
    print("\nVerifying sample data...")
    
    total = len(SAMPLE_DATA)
    green_count = sum(1 for item in SAMPLE_DATA if item['healthy'] and item['status'] == 'running')
    failed_count = sum(1 for item in SAMPLE_DATA if item['status'] == 'failed')
    pending_count = sum(1 for item in SAMPLE_DATA if item['status'] == 'pending')
    
    print(f"Sample data summary:")
    print(f"  - Total items: {total}")
    print(f"  - Green items (healthy + running): {green_count}")
    print(f"  - Failed items: {failed_count}")
    print(f"  - Pending items: {pending_count}")
    
    # Ensure we have a good mix for testing
    assert green_count > 0, "Need at least one green item for testing"
    assert (failed_count + pending_count) > 0, "Need at least one non-green item for testing"
    
    print("✅ Sample data verification passed!")

def main():
    """Run all tests"""
    print("🧪 Running NTH Map Query Tests\n")
    
    try:
        verify_sample_data()
        test_query_green_rows()
        test_data_api()
        test_web_interface()
        
        print("\n🎉 All tests passed! The query for showing rows that appear in green on the NTH map is working correctly.")
        return 0
    
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        return 1

if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)