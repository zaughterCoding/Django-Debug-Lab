from lab.models import Post


def archive(pk):
    Post.objects.filter(pk=pk).delete()
