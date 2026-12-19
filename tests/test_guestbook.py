def test_home_lists_seed_entries(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Signed from the seed data." in response.data
    assert b"2 entries in the database." in response.data


def test_signing_adds_an_entry(client):
    client.post("/", data={"name": "Linus", "message": "Hello from the test"})
    response = client.get("/")
    assert b"Hello from the test" in response.data
    assert client.get("/health").get_json() == {"ok": True, "entries": 3}


def test_blank_entries_are_ignored(client):
    client.post("/", data={"name": "", "message": ""})
    assert client.get("/health").get_json()["entries"] == 2
