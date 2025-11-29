import requests

def test_get_users():
    r=requests.get("https://reqres.in/api/users?page=2")
    assert r.status_code==200
    assert "data" in r.json()
