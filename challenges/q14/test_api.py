from lab.models import Post, Comment
from . import views


def test_retained():
    p = Post.objects.create(title="Water")
    Comment.objects.create(post=p, text="Clear")
    views.archive(p.id)
    assert Post.objects.filter(pk=p.pk, archived=True).exists()
    assert p.comments.count() == 1


def test_repeated():
    p = Post.objects.create(title="Keep")
    views.archive(p.id)
    views.archive(p.id)
    assert Post.objects.count() == 1
