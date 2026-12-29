import pytest
from django.urls import path
from lab.models import Member, Post
from . import views

urlpatterns = [path("api/", views.endpoint)]


@pytest.mark.parametrize("named", [True, False])
def test_panel(client, named):
    author = Member.objects.create(name="Lee") if named else None
    Post.objects.create(title="Sun", body="One  two", author=author)
    assert client.get("/api/").json() == {
        "title": "Sun", "author": {"name": "Lee"} if named else None, "wordCount": 2
    }
