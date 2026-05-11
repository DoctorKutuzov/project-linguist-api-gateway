"""
Тесты для эндпоинтов работы с файлами.
"""
import io

def test_upload_file(client, auth_token):
    # Создаём фиктивный файл
    file_content = b"fake audio data"
    files = {"file": ("test.mp3", io.BytesIO(file_content), "audio/mpeg")}
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post("/v1/files/upload", files=files, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert "file_id" in data

def test_download_result(client, auth_token):
    # Сначала загружаем файл, чтобы получить file_id
    file_content = b"fake audio"
    files = {"file": ("test.mp3", io.BytesIO(file_content), "audio/mpeg")}
    headers = {"Authorization": f"Bearer {auth_token}"}
    upload_resp = client.post("/v1/files/upload", files=files, headers=headers)
    assert upload_resp.status_code == 201
    file_id = upload_resp.json()["file_id"]

    # Пытаемся скачать результат (в DEBUG должен вернуться PDF)
    response = client.get(f"/v1/files/{file_id}/download")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"