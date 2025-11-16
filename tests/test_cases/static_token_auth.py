"""Tests to check static token authentication."""
import phpypam
import pytest
import yaml


with open('tests/vars/server.yml') as c:
    server = yaml.safe_load(c)


def test_static_token_auth_success():
    """Test static token authentication.
    
    Test whether a connection to API can be established using
    a static token (ssl_code security mode).
    """
    connection_kwargs = {
        'url': server['url'],
        'app_id': 'static_app',
        'token': server['static_token'],
        'ssl_verify': server['ssl_verify']
    }
    
    pi = phpypam.api(**connection_kwargs)
    
    # Token should be set directly from static token
    assert isinstance(pi, phpypam.api)
    assert pi.get_token() == server['static_token']
    
    # Test that we can actually use the API
    controllers = pi.controllers()
    assert isinstance(controllers, set)
    assert len(controllers) > 0


