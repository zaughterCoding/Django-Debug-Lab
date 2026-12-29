from lab.models import Post, Comment
from . import views


def test_reply():
    p = Post.objects.create(title="Stars")
    reply = views.add(p.pk, " Nice ")
    assert reply.post == p
    assert p.comments.get().text == "Nice"


def test_no_parent():
    assert views.add(100, "Hi") is None
    assert not Comment.objects.exists()
