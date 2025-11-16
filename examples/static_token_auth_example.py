"""Example demonstrating static token-based authentication with phpypam.

This example shows how to use a static API token to authenticate
with phpIPAM without using username and password credentials.
"""
import phpypam

# Example 1: Static token authentication
# Use this when you have a pre-generated static API token
print("=== Static Token Authentication ===")
connection_params = {
    'url': 'https://ipam.example.com',
    'app_id': 'your_app_id',
    'token': 'your_static_api_token_here',  # Static token from phpIPAM
    'ssl_verify': True
}

try:
    pi = phpypam.api(**connection_params)
    
    # Get all available controllers
    controllers = pi.controllers()
    print(f"Available controllers: {controllers}")
    
    # Get sections
    sections = pi.get_entity(controller='sections')
    print(f"Sections: {sections}")
    
except Exception as e:
    print(f"Error: {e}")


# Example 2: Traditional username/password authentication
# For comparison - this is how authentication worked before
print("\n=== Username/Password Authentication ===")
traditional_params = {
    'url': 'https://ipam.example.com',
    'app_id': 'your_app_id',
    'username': 'apiuser',
    'password': 'apiP455wd',
    'ssl_verify': True
}

try:
    pi_traditional = phpypam.api(**traditional_params)
    
    # Get the dynamically generated token
    token = pi_traditional.get_token()
    print(f"Dynamic token: {token}")
    
except Exception as e:
    print(f"Error: {e}")
