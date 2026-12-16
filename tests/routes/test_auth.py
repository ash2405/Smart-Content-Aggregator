from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.core.seciruty import create_access_token
from app.exceptions.exceptions_log import BadRequestException


# def test_login(client:TestClient):

#     mock_response = {
#         "access_token": "test_access_token",
#         "token_type": "bearer"
#     }

#     login_data = {
#         "email": "test@example.com",
#         "password": "password123"
#     }

#     with patch("app.routes.user.user_login_service",
#                new_callable=AsyncMock,
#                return_value=mock_response) as mock_login:

#         response = client.post("/user/login",json=login_data)

#         assert response.status_code == 200
#         data = response.json()

#         assert data["access_token"] == mock_response["access_token"]
#         assert data["token_type"] == mock_response["token_type"]

#         mock_login.assert_awaited_once()

# def test_invalid_login(client:TestClient):
    
#     login_data = {
#         "email": "test@example.com",
#         "password": "password123"
#     }

#     with patch("app.routes.user.user_login_service",
#                new_callable=AsyncMock,
#                side_effect=BadRequestException("Invalid credentials.")) as mock_login:
#         response = client.post('/user/login',json=login_data)

#         assert response.status_code == 400

#         data = response.json()

#         assert data["detail"] == "Invalid credentials."

#         mock_login.assert_awaited_once()


# def test_user_Unauthorized(client:TestClient):
#     login_data = {
#          "email": "test@example.com",
#          "password": "password123"
#      }

#     with patch("app.routes.user.user_login_service",
#                new_callable=AsyncMock,
#                side_effect=BadRequestException("Invalid credentials.")) as mock_user:
#         response = client.post('/user/login',json=login_data)

#         assert response.status_code == 400

#         data = response.json()

#         assert data["detail"] == "Invalid credentials."

#         mock_user.assert_awaited_once()


# def test_admin_dashboard_without_token(client: TestClient):

#     response = client.get("/user/admin/dashboard")

#     assert response.status_code == 401

# def test_admin_dashboard_invalid_token(client: TestClient):

#     headers = {
#         "Authorization": "Bearer invalid_token"
#     }

#     response = client.get(
#         "/user/admin/dashboard",
#         headers=headers
#     )

#     assert response.status_code == 401


def test_access_rquried(client:TestClient):

    token = create_access_token(
        data={
            "sub" : "NORMAL_USER_ID"
        }
    )

    header = {
        "Authorization" : f"bearer {token}"
    }

    response = client.get("/articles",
                          headers=header)

    assert response.status_code == 403
    assert response.json()['detail'] == "Admin Access required."


def test_admin_can_access_dashboard(client: TestClient):

    token = create_access_token(
        data={"sub": "ADMIN_USER_ID"}
    )

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/user/admin/dashboard",
        headers=headers
    )

    assert response.status_code == 200