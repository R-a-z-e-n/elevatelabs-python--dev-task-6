#!/usr/bin/env python
"""
Test script to verify the Flask application runs correctly.
Run this to check if all dependencies are installed and the app starts.
"""

import sys
import os

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import app
    print("✓ Flask app imported successfully")
except ImportError as e:
    print(f"✗ Error importing Flask app: {e}")
    sys.exit(1)

def test_routes():
    """Test that all routes are accessible"""
    with app.test_client() as client:
        routes_to_test = [
            ('/', 'Home Page'),
            ('/portfolio', 'Portfolio Page'),
            ('/about', 'About Page'),
            ('/contact', 'Contact Page'),
        ]
        
        print("\nTesting Routes:")
        print("-" * 50)
        
        for route, name in routes_to_test:
            try:
                response = client.get(route)
                status = "✓" if response.status_code == 200 else f"✗ ({response.status_code})"
                print(f"{status} {name:20} {route:20} Status: {response.status_code}")
            except Exception as e:
                print(f"✗ {name:20} {route:20} Error: {e}")
        
        # Test 404 error
        print("\nTesting Error Handling:")
        print("-" * 50)
        response = client.get('/nonexistent')
        status = "✓" if response.status_code == 404 else "✗"
        print(f"{status} 404 Page          /nonexistent         Status: {response.status_code}")

def test_form_submission():
    """Test contact form submission"""
    with app.test_client() as client:
        print("\nTesting Form Submission:")
        print("-" * 50)
        
        test_data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Subject',
            'message': 'This is a test message'
        }
        
        try:
            response = client.post('/contact', data=test_data)
            status = "✓" if response.status_code == 200 else f"✗ ({response.status_code})"
            print(f"{status} Form Submission     Status: {response.status_code}")
        except Exception as e:
            print(f"✗ Form Submission    Error: {e}")

if __name__ == '__main__':
    print("=" * 50)
    print("Flask Portfolio Website - Test Suite")
    print("=" * 50)
    
    # Test routes
    test_routes()
    
    # Test form
    test_form_submission()
    
    print("\n" + "=" * 50)
    print("All tests completed!")
    print("=" * 50)
    print("\nTo start the application, run:")
    print("  python app.py")
    print("\nThen open: http://localhost:5000")
