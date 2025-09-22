import requests

def test_paper():
    base_url="http://localhost:8080"
    paperId=1001
    url=f"{base_url}/paper/{paperId}"

    response=requests.get(url)

    assert response.status_code==200
    json=response.json()
