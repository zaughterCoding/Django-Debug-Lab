import pytest
from django.urls import path
from lab.models import Member, Post
from . import views

urlpatterns = [path("api/", views.endpoint)]


@pytest.fixture
def editor():
    return Member.objects.create(name="Ari", email="ari@example.org")


def send(client, method, editor, payload):
    headers = {"X-Editor": str(editor.pk)}
    return getattr(client, method)("/api/", payload, content_type="application/json", headers=headers)


def test_draft(client, editor):
    r = send(client, "post", editor, {"title": " Low tide ", "published": True, "body": "Sea glass"})
    assert r.status_code == 201
    p = Post.objects.get()
    assert r.json() == {"id": p.pk, "title": "Low tide", "body": "Sea glass", "published": False,
                        "author": {"id": editor.pk, "name": "Ari"}}
    assert p.author == editor and not p.published


def test_persist(client, editor):
    p = Post.objects.create(title="Wind", author=editor)
    for value in (True, False):
        r = send(client, "patch", editor, {"id": p.id, "published": value})
        assert r.status_code == 200
        assert r.json()["published"] is value
        p.refresh_from_db()
        assert p.published is value


def test_feed(client, editor):
    for title in ("First", "Draft", "Last"):
        Post.objects.create(title=title, author=editor, published=title != "Draft")
    rows = client.get("/api/").json()
    assert [p["title"] for p in rows] == ["Last", "First"]
    assert rows[0]["author"] == {"name": "Ari", "id": editor.id}


@pytest.mark.parametrize("title", [" ", 9, None])
def test_bad_title(client, editor, title):
    assert send(client, "post", editor, {"title": title}).status_code == 400
    assert not Post.objects.exists()


def test_unknown(client, editor):
    assert client.post("/api/").status_code == 401
    assert send(client, "patch", editor, {"id": 999}).status_code == 404


def test_rights(client, editor):
    other = Member.objects.create(email="other@example.org")
    p = Post.objects.create(title="Wind", author=editor)
    assert send(client, "patch", other, {"id": p.id, "published": True}).status_code == 403
    assert send(client, "patch", editor, {"id": p.id, "published": 1}).status_code == 400
    p.refresh_from_db()
    assert not p.published
