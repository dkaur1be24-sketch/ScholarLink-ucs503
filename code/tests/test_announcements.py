
"""
Tests for the Admin Announcements feature.
"""

from app.core.enums import UserRole
from tests.conftest import auth_headers


def test_admin_can_create_announcement(client, make_user):
    """An administrator should be able to create an announcement."""

    make_user(
        email="admin@example.com",
        role=UserRole.ADMIN
    )

    headers = auth_headers(
        client,
        "admin@example.com",
        "password123"
    )

    response = client.post(
        "/announcements",
        json={
            "title": "Important Notice",
            "content": "The library will remain closed tomorrow."
        },
        headers=headers
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Important Notice"
    assert data["content"] == "The library will remain closed tomorrow."
    assert data["id"] is not None
    assert data["created_by_id"] is not None
    assert data["created_at"] is not None
    assert data["updated_at"] is not None


def test_student_cannot_create_announcement(client, make_user):
    """A student should not be allowed to create announcements."""

    make_user(
        email="student@example.com",
        role=UserRole.STUDENT
    )

    headers = auth_headers(
        client,
        "student@example.com",
        "password123"
    )

    response = client.post(
        "/announcements",
        json={
            "title": "Student Announcement",
            "content": "This should not be allowed."
        },
        headers=headers
    )

    assert response.status_code == 403


def test_authenticated_student_can_view_announcements(
    client, make_user
):
    """An authenticated student should be able to view announcements."""

    make_user(
        email="admin@example.com",
        role=UserRole.ADMIN
    )

    admin_headers = auth_headers(
        client,
        "admin@example.com",
        "password123"
    )

    client.post(
        "/announcements",
        json={
            "title": "Welcome",
            "content": "Welcome to ScholarLink!"
        },
        headers=admin_headers
    )

    make_user(
        email="student@example.com",
        role=UserRole.STUDENT
    )

    student_headers = auth_headers(
        client,
        "student@example.com",
        "password123"
    )

    response = client.get(
        "/announcements",
        headers=student_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Welcome"


def test_admin_can_view_announcements(client, make_user):
    """Administrators should also be able to view announcements."""

    make_user(
        email="admin@example.com",
        role=UserRole.ADMIN
    )

    headers = auth_headers(
        client,
        "admin@example.com",
        "password123"
    )

    response = client.get(
        "/announcements",
        headers=headers
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_unauthenticated_user_cannot_view_announcements(client):
    """Unauthenticated users should not be able to view announcements."""

    response = client.get("/announcements")

    assert response.status_code == 401


def test_unauthenticated_user_cannot_create_announcement(client):
    """Unauthenticated users should not be able to create announcements."""

    response = client.post(
        "/announcements",
        json={
            "title": "Unauthorized",
            "content": "This should not be allowed."
        }
    )

    assert response.status_code == 401


def test_announcement_rejects_blank_title(client, make_user):
    """An announcement with a blank title should be rejected."""

    make_user(
        email="admin@example.com",
        role=UserRole.ADMIN
    )

    headers = auth_headers(
        client,
        "admin@example.com",
        "password123"
    )

    response = client.post(
        "/announcements",
        json={
            "title": "   ",
            "content": "Some announcement content."
        },
        headers=headers
    )

    assert response.status_code == 422


def test_announcement_rejects_blank_content(client, make_user):
    """An announcement with blank content should be rejected."""

    make_user(
        email="admin@example.com",
        role=UserRole.ADMIN
    )

    headers = auth_headers(
        client,
        "admin@example.com",
        "password123"
    )

    response = client.post(
        "/announcements",
        json={
            "title": "Valid title",
            "content": "   "
        },
        headers=headers
    )

    assert response.status_code == 422
