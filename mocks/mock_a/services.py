def render(post):
    return {
        "id": post.pk,
        "title": post.title,
        "body": post.body,
        "published": post.published,
        "author": post.author,
    }


def publish_state(post, flag):
    post.published = flag
