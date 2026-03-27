#!/usr/bin/env python3
"""Test script to verify the Horizon Sync project is running correctly."""

import json
import urllib.request
import urllib.error

def test_health_endpoints():
    """Test health endpoints for all services."""
    print("=" * 60)
    print("Testing Health Endpoints")
    print("=" * 60)
    
    # Test Identity Service
    try:
        with urllib.request.urlopen('http://localhost:8000/health') as response:
            data = json.loads(response.read())
            print(f"✓ Identity Service: {data.get('status')}")
    except Exception as e:
        print(f"✗ Identity Service: {e}")
    
    # Test Core Service
    try:
        with urllib.request.urlopen('http://localhost:8001/health') as response:
            data = json.loads(response.read())
            print(f"✓ Core Service: {data.get('status')}")
    except Exception as e:
        print(f"✗ Core Service: {e}")
    
    # Test Frontend
    try:
        with urllib.request.urlopen('http://localhost:5000/') as response:
            print(f"✓ Frontend Service: Running (status {response.status})")
    except Exception as e:
        print(f"✗ Frontend Service: {e}")

def test_login():
    """Test login endpoint."""
    print("\n" + "=" * 60)
    print("Testing Login")
    print("=" * 60)
    
    data = json.dumps({
        "email": "admin@example.com",
        "password": "Admin123!"
    }).encode('utf-8')
    
    req = urllib.request.Request(
        'http://localhost:8000/api/v1/identity/login',
        data=data,
        headers={'Content-Type': 'application/json'}
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read())
            print(f"✓ Login successful!")
            print(f"  User: {result.get('user', {}).get('email')}")
            print(f"  Token: {result.get('access_token', '')[:20]}...")
            return result.get('access_token')
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        print(f"✗ Login failed: {e.code} - {error_body}")
        return None

def test_authenticated_endpoint(token):
    """Test an authenticated endpoint."""
    print("\n" + "=" * 60)
    print("Testing Authenticated Endpoint")
    print("=" * 60)
    
    if not token:
        print("✗ No token available, skipping authenticated test")
        return
    
    req = urllib.request.Request(
        'http://localhost:8000/api/v1/identity/me',
        headers={'Authorization': f'Bearer {token}'}
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read())
            print(f"✓ Authenticated request successful!")
            print(f"  User ID: {data.get('id')}")
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        print(f"✗ Authenticated request failed: {e.code} - {error_body}")

if __name__ == "__main__":
    # Test health endpoints
    test_health_endpoints()
    
    # Test login
    token = test_login()
    
    # Test authenticated endpoint
    test_authenticated_endpoint(token)
    
    print("\n" + "=" * 60)
    print("Test Summary Complete!")
    print("=" * 60)
    print("\nTo access the APIs:")
    print("  - Identity Service: http://localhost:8000")
    print("  - Identity Docs:    http://localhost:8000/docs")
    print("  - Core Service:     http://localhost:8001")
    print("  - Core Docs:        http://localhost:8001/docs")
    print("  - Frontend:         http://localhost:5000")

