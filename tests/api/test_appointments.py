def test_get_appointments(client):
    response = client.get("/api/appointments")
    assert response.status_code == 200


def test_get_appointment(client):
    response = client.get("/api/appointments/1")
    assert response.status_code == 200


def test_create_appointment(client):
    response = client.post("/api/appointments", json={"appointment_name": ""})
    assert response.status_code == 201


def test_delete_appointment(client):
    response = client.delete("/api/appointments/1")
    assert response.status_code == 200
