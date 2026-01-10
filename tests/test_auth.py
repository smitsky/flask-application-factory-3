def test_login_page(client):
    """Test that the login page loads correctly."""
    response = client.get('/auth/login')
    
    # Check that the page loads (Status code 200)
    assert response.status_code == 200
    
    # Check that our base.html and login.html content is there
    assert b"Login" in response.data

def test_register_page(client):
    """Test that the register page loads correctly."""
    response = client.get('/auth/register')
    assert response.status_code == 200
    assert b"Register" in response.data

def test_login_success(client):
    """Test that a user can login with the correct credentials."""
    response = client.post('/auth/login', data={
        'username': 'admin',
        'password': 'secret123'
    }, follow_redirects=True)
    
    # After a successful login, we should be redirected to the home page
    # and see some indication that we are logged in (or just the home page content)
    assert response.status_code == 200
    assert len(response.history) > 0  # Proves a redirect happened