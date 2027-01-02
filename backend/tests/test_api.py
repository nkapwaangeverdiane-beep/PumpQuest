from app import api


def test_module_1(tmp_path, monkeypatch):
    monkeypatch.setattr(api, "PROGRESSION", tmp_path / "p.json")
    client = api.app.test_client()
    assert len(client.get("/api/exercices").json) == 15
    assert "transitions" not in client.get("/api/exercices/1").json

    faux = {"etats": ["q0"], "initial": "q0", "finaux": ["q0"],
            "transitions": [["q0", "a", "q0"], ["q0", "b", "q0"]]}
    url = "/api/exercices/1/soumettre"
    reponse = client.post(url, json={"pseudo": "awa", "automate": faux}).json
    assert reponse["contre_exemple"] == "a"

    bon = api.EXERCICES[1]
    reponse = client.post(url, json={"pseudo": "awa", "automate": bon}).json
    assert reponse["juste"]
    assert reponse["points"] == 85


def test_module_2():
    client = api.app.test_client()
    numero = client.post("/api/parties", json={"langage": "anbn"}).json["id"]
    base = f"/api/parties/{numero}"
    client.post(base + "/p", json={"p": 3})
    assert client.post(base + "/mot", json={"mot": "ab"}).status_code == 400
    client.post(base + "/mot", json={"mot": "aaabbb"})
    client.post(base + "/decoupage", json={"x": "a", "y": "a", "z": "abbb"})
    reponse = client.post(base + "/i", json={"i": 2}).json
    assert reponse["gagnant"] == "adversaire"
    assert reponse["langage_regulier"] is False
