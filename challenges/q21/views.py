from lab.models import Post, Comment


def add(post_id, text):
    if not Post.objects.filter(pk=post_id).exists():
        return None
    return Comment.objects.create(post=post_id, text=text.strip())
