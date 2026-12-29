from django.db import models


class Member(models.Model):
    name = models.CharField(max_length=60)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    balance = models.IntegerField(default=0)


class Post(models.Model):
    title = models.CharField(max_length=100)
    body = models.TextField(blank=True)
    author = models.ForeignKey(Member, related_name="posts", on_delete=models.CASCADE, null=True)
    published = models.BooleanField(default=False)
    archived = models.BooleanField(default=False)


class Comment(models.Model):
    post = models.ForeignKey(Post, related_name="comments", on_delete=models.CASCADE)
    text = models.TextField()


class Product(models.Model):
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)
    price = models.PositiveIntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)


class Order(models.Model):
    buyer = models.ForeignKey(Member, related_name="orders", on_delete=models.CASCADE, null=True)
    status = models.CharField(max_length=30, default="open")
    day = models.DateField(null=True)


class Line(models.Model):
    order = models.ForeignKey(Order, related_name="lines", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()


class Reservation(models.Model):
    room = models.CharField(max_length=40)
    owner = models.ForeignKey(Member, on_delete=models.CASCADE)
    start = models.DateTimeField()
    end = models.DateTimeField()
    cancelled = models.BooleanField(default=False)
