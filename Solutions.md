# Django Debug Lab · 复盘手册

先完成练习再打开对应章节。每段代码都是通过配套测试的完整业务文件。

## 01 · Field Notes

原生 Django 的 POST 字典读取表单。JSON 请求体需要解析为 Python 字典，格式错误要在写库前拒绝。

### challenges/q01/views.py

```python
import json
from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    try:
        data = json.loads(request.body)
    except ValueError:
        return JsonResponse({}, status=400)
    title = data.get("title")
    body = data.get("body")
    if not title or not body:
        return JsonResponse({}, status=400)
    post = Post.objects.create(title=title, body=body)
    return JsonResponse({"id": post.pk, "title": post.title}, status=201)
```

## 02 · Access Badge

请求头和 URL 参数来自不同渠道。headers 按大小写不敏感的名称取值。

### challenges/q02/views.py

```python
from django.http import JsonResponse


def endpoint(request):
    agent = request.headers.get("X-Agent", "").strip()
    return JsonResponse({"agent": agent}, status=200 if agent else 401)
```

## 03 · Product Window

查询参数有值时是字符串，默认值却可能是整数。比较前统一类型并处理转换失败。

### challenges/q03/views.py

```python
from django.http import JsonResponse
from lab.models import Product


def endpoint(request):
    try:
        limit = int(request.GET.get("limit", 3))
    except ValueError:
        return JsonResponse({}, status=400)
    if not 1 <= limit <= 10:
        return JsonResponse({}, status=400)
    names = Product.objects.order_by("id").values_list("name", flat=True)
    return JsonResponse({"names": list(names[:limit])})
```

## 04 · Profile Card

空字符串代表清空，None 表示保留，数字 0 需要拒绝。仅凭真假值会把三者混在一起。

### challenges/q04/views.py

```python
import json
from django.http import JsonResponse
from lab.models import Member


def endpoint(request):
    member = Member.objects.get()
    bio = json.loads(request.body).get("bio")
    if bio is None:
        return JsonResponse({"bio": member.bio})
    if not isinstance(bio, str):
        return JsonResponse({}, status=400)
    member.bio = bio.strip()
    member.save()
    return JsonResponse({"bio": member.bio})
```

## 05 · Supplier Portal

根据 Content-Type 区分 JSON 与表单。

### challenges/q05/views.py

```python
import json
from django.http import JsonResponse


def endpoint(request):
    try:
        data = json.loads(request.body) if request.content_type == "application/json" else request.POST
    except ValueError:
        return JsonResponse({}, status=400)
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return JsonResponse({}, status=400)
    return JsonResponse({"name": name.strip()}, status=201)
```

## 06 · Article Desk

Model 实例无法直接编码成 JSON。按接口约定选出字段。

### challenges/q06/views.py

```python
from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    title = request.POST.get("title", "").strip()
    if not title:
        return JsonResponse({}, status=400)
    article = Post.objects.create(title=title)
    return JsonResponse({"article": {"id": article.pk, "title": article.title}}, status=201)
```

## 07 · Comment Feed

values 返回惰性 QuerySet。将其求值为字典列表后再交给 JSON 编码器。

### challenges/q07/views.py

```python
from django.http import JsonResponse
from lab.models import Comment


def endpoint(request):
    items = Comment.objects.order_by("id").values("text")
    return JsonResponse({"comments": list(items)})
```

## 08 · Guest List

原生 JsonResponse 默认要求顶层为字典。顶层列表需要显式允许。

### challenges/q08/views.py

```python
from django.http import JsonResponse
from lab.models import Member


def endpoint(request):
    names = list(Member.objects.order_by("name").values_list("name", flat=True))
    return JsonResponse(names, safe=False)
```

## 09 · Release Desk

响应对象会编码数据。二次编码会把字典变成字符串，创建成功还需要 201。

### challenges/q09/views.py

```python
import json
from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    title = request.POST.get("title", "").strip()
    if not title:
        return JsonResponse({}, status=400)
    post = Post.objects.create(title=title, published=True)
    return JsonResponse({"published": post.published}, status=201)
```

## 10 · Reading Panel

外键允许为空。嵌套对象的层级和键名要与前端契约一致。

### challenges/q10/views.py

```python
from django.http import JsonResponse
from lab.models import Post


def endpoint(request):
    post = Post.objects.get()
    return JsonResponse({
        "title": post.title,
        "author": {"name": post.author.name} if post.author else None,
        "wordCount": len(post.body.split()),
    })
```

## 11 · Account Desk

构造模型只发生在内存里，保存后数据库才会分配主键。

### challenges/q11/views.py

```python
from lab.models import Member


def enroll(name, email):
    member = Member(name=name.strip(), email=email)
    member.save()
    return member.pk
```

## 12 · Member Lookup

get 找不到会抛异常，first 找不到返回 None。

### challenges/q12/views.py

```python
from django.http import JsonResponse
from lab.models import Member


def endpoint(request, pk):
    member = Member.objects.filter(pk=pk).first()
    if member is None:
        return JsonResponse({"error": "unknown member"}, status=404)
    return JsonResponse({"name": member.name})
```

## 13 · Receiving Dock

update_fields 决定写入列，内存值正确不代表持久化成功。

### challenges/q13/views.py

```python
def receive(item, count):
    item.stock += count
    item.save(update_fields=["stock"])
    return item.stock
```

## 14 · Reading Archive

审计需要保留记录。修改归档标记不会触发外键级联删除。

### challenges/q14/views.py

```python
from lab.models import Post


def archive(pk):
    Post.objects.filter(pk=pk).update(archived=True)
```

## 15 · Invite Queue

先规范化邮箱，再用数据库唯一约束与 get_or_create 区分新增和重复。

### challenges/q15/views.py

```python
from django.http import JsonResponse
from lab.models import Member


def endpoint(request):
    email = request.POST.get("email", "").strip().lower()
    if not email:
        return JsonResponse({}, status=400)
    person, created = Member.objects.get_or_create(email=email)
    if not created:
        return JsonResponse({}, status=409)
    return JsonResponse({"id": person.id}, status=201)
```

## 16 · Trail Catalog

Python 的 and 会提前求值。用 Q 的按位运算符组合数据库条件。

### challenges/q16/views.py

```python
from django.db.models import Q
from lab.models import Product


def search(term):
    rows = Product.objects.filter(stock__gt=0)
    matches = Q(name__icontains=term) | Q(description__icontains=term)
    return list(rows.filter(matches).order_by("id").values_list("name", flat=True))
```

## 17 · Dispatch Board

默认排除条件只在没有显式状态时生效。多个状态用集合查询。

### challenges/q17/views.py

```python
from lab.models import Order


def visible(statuses):
    orders = Order.objects.all()
    if statuses:
        orders = orders.filter(status__in=statuses)
    else:
        orders = orders.exclude(status="cancelled")
    return list(orders.order_by("id").values_list("id", flat=True))
```

## 18 · Ledger Window

闭区间左右端点均计入，单日查询也应返回数据。

### challenges/q18/views.py

```python
from lab.models import Order


def window(start, end):
    return Order.objects.filter(day__gte=start, day__lte=end).count()
```

## 19 · Staff Directory

将排序键统一小写，同名使用主键升序保证顺序稳定。

### challenges/q19/views.py

```python
from django.db.models.functions import Lower
from lab.models import Member


def directory():
    return list(Member.objects.order_by(Lower("name"), "id").values_list("email", flat=True))
```

## 20 · Order History

页码从一开始，切片从零开始。余下不足一页也要计入。

### challenges/q20/views.py

```python
from lab.models import Order


def page(number, size):
    rows = Order.objects.order_by("-id").values_list("pk", flat=True)
    pages = (rows.count() + size - 1) // size
    offset = (number - 1) * size
    return list(rows[offset:offset + size]), pages
```

## 21 · Discussion Thread

外键属性接收模型实例，带 _id 的列接收主键值。

### challenges/q21/views.py

```python
from lab.models import Post, Comment


def add(post_id, text):
    if not Post.objects.filter(pk=post_id).exists():
        return None
    return Comment.objects.create(post_id=post_id, text=text.strip())
```

## 22 · Buyer Receipts

从全表重新查询会丢掉买家范围。继续过滤反向关联的结果。

### challenges/q22/views.py

```python
from lab.models import Order


def receipts(member):
    rows = member.orders.all()
    rows = rows.filter(status="paid")
    return list(rows.order_by("-id").values_list("pk", flat=True))
```

## 23 · Purchase Search

多条明细命中会让 JOIN 重复返回同一订单。按订单去重。

### challenges/q23/views.py

```python
from django.db.models import Q
from lab.models import Order


def find(term):
    hits = Order.objects.filter(
        Q(buyer__name__icontains=term) | Q(lines__product__name__icontains=term)
    )
    return list(hits.distinct().order_by("id").values_list("id", flat=True))
```

## 24 · Daily Sales

Count 统计非空记录，Sum 累加数值。空集合要明确默认值。

### challenges/q24/views.py

```python
from django.db.models import Sum, Count
from lab.models import Line


def sales():
    paid = Line.objects.filter(order__status="paid")
    return paid.aggregate(lines=Count("id"), units=Sum("quantity", default=0))
```

## 25 · Warehouse Statement

每行先乘数量与单价再分组求和。金额降序，主键升序。

### challenges/q25/views.py

```python
from django.db.models import Sum, F
from lab.models import Line


def statement():
    return list(
        Line.objects.filter(order__status="paid")
        .values("product_id")
        .annotate(units=Sum("quantity"), cents=Sum(F("quantity") * F("product__price")))
        .order_by("-cents", "product_id")
    )
```

## 26 · Review Box

DRF 用 request.data 读取解析后的 JSON，data 关键字将输入送入校验流程。

### challenges/q26/views.py

```python
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response


class Review(serializers.Serializer):
    rating = serializers.IntegerField(min_value=1, max_value=5)
    text = serializers.CharField()


@api_view(["POST"])
def endpoint(request):
    review = Review(data=request.data)
    if not review.is_valid():
        return Response(review.errors, status=400)
    return Response(review.validated_data, status=201)
```

## 27 · Member Registration

校验失败返回 errors。成功后保存实例，使用 data 得到含数据库主键的输出。

### challenges/q27/views.py

```python
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from lab.models import Member


class Profile(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "name", "email", "bio"]


@api_view(["POST"])
def endpoint(request):
    form = Profile(data=request.data)
    if not form.is_valid():
        return Response(form.errors, status=400)
    form.save()
    return Response(form.data, status=201)
```

## 28 · Newsstand

QuerySet 表示多条记录，序列化时声明 many=True，包括空列表。

### challenges/q28/views.py

```python
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from lab.models import Post


class Headline(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ["id", "title"]


@api_view(["GET"])
def endpoint(request):
    articles = Post.objects.filter(published=True).order_by("id")
    return Response(Headline(articles, many=True).data)
```

## 29 · Account Settings

传入现有实例才是更新。partial 允许 PATCH 省略必填字段。

### challenges/q29/views.py

```python
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from lab.models import Member


class Profile(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "name", "email", "bio"]


@api_view(["PATCH"])
def endpoint(request, pk):
    member = Member.objects.filter(pk=pk).first()
    if member is None:
        return Response({}, status=404)
    form = Profile(member, data=request.data, partial=True)
    form.is_valid(raise_exception=True)
    form.save()
    return Response(form.data)
```

## 30 · Credit Transfer

第二次写入抛异常时，第一次扣款也必须回滚。单个事务包住两次操作。

### challenges/q30/views.py

```python
from django.db import transaction
from lab.models import Member


def credit(member, amount):
    member.balance += amount
    member.save()


@transaction.atomic
def transfer(source_id, target_id, amount):
    source = Member.objects.get(pk=source_id)
    target = Member.objects.get(pk=target_id)
    if amount <= 0 or source.balance < amount:
        raise ValueError("invalid amount")
    source.balance -= amount
    source.save()
    credit(target, amount)
```

## 31 · Check-in Window

去掉时区会把本地钟面时间当成相同基准。保留偏移后比较同一个瞬间，边界包含等号。

### challenges/q31/views.py

```python
from datetime import datetime


def allowed(deadline, now):
    cutoff = datetime.fromisoformat(deadline)
    if cutoff.tzinfo is None:
        raise ValueError("missing offset")
    return now <= cutoff
```

## 32 · Refund Receipt

Python round 的半值取偶不符合要求。非负整数按十分之一计费，加 5 后整除 10 可实现半入。

### challenges/q32/views.py

```python
def refund(subtotal, damaged):
    if damaged:
        return subtotal
    fee = (subtotal + 5) // 10
    return subtotal - fee
```

## A · Tidepool Journal

JSON 输入、作者嵌套表示、公开列表过滤和保存状态分别验证。先确认写入成功，再重新读取数据库。

### mocks/mock_a/views.py

```python
import json
from django.http import JsonResponse
from lab.models import Member, Post


from .services import publish_state, render


def endpoint(request):
    if request.method == "GET":
        posts = Post.objects.filter(published=True).order_by("-id")
        return JsonResponse([render(p) for p in posts], safe=False)

    editor = Member.objects.filter(pk=request.headers.get("X-Editor")).first()
    if editor is None:
        return JsonResponse({}, status=401)
    data = json.loads(request.body)
    if request.method == "POST":
        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return JsonResponse({}, status=400)
        post = Post.objects.create(title=title.strip(), body=data.get("body", ""), author=editor)
        return JsonResponse(render(post), status=201)

    post = Post.objects.filter(pk=data.get("id")).first()
    if not post:
        return JsonResponse({}, status=404)
    if post.author_id != editor.id:
        return JsonResponse({}, status=403)
    flag = data.get("published")
    if not isinstance(flag, bool):
        return JsonResponse({}, status=400)
    publish_state(post, flag)
    return JsonResponse(render(post))
```

### mocks/mock_a/services.py

```python
def render(post):
    return {
        "id": post.pk,
        "title": post.title,
        "body": post.body,
        "published": post.published,
        "author": {"id": post.author_id, "name": post.author.name},
    }


def publish_state(post, flag):
    post.published = flag
    post.save(update_fields=["published"])
```

## B · Trail Shop

排除布尔值，合并数量，按件算总价。让库存异常离开事务边界后再由视图转换为 409。

### mocks/mock_b/views.py

```python
import json
from django.http import JsonResponse
from lab.models import Product, Order


from .cart import add, checkout, totals, Unavailable


def endpoint(request):
    data = json.loads(request.body)
    order = Order.objects.filter(pk=data.get("order")).first()
    if not order:
        return JsonResponse({}, status=404)
    if order.status != "open":
        return JsonResponse({}, status=409)
    if data.get("checkout"):
        try:
            checkout(order)
        except Unavailable:
            return JsonResponse({}, status=409)
        return JsonResponse(totals(order))
    qty = data.get("quantity")
    if type(qty) is not int or qty < 1:
        return JsonResponse({}, status=400)
    item = Product.objects.filter(pk=data.get("product")).first()
    if not item:
        return JsonResponse({}, status=404)
    created = add(order, item, qty)
    return JsonResponse(totals(order), status=201 if created else 200)
```

### mocks/mock_b/cart.py

```python
from django.db import transaction
from lab.models import Line


class Unavailable(Exception):
    pass


def add(order, item, qty):
    line, created = Line.objects.get_or_create(order=order, product=item, defaults={"quantity": qty})
    if not created:
        line.quantity += qty
        line.save()
    return created


def totals(order):
    lines = order.lines.select_related("product")
    return {"units": sum(x.quantity for x in lines), "cents": sum(x.product.price * x.quantity for x in lines)}


@transaction.atomic
def checkout(order):
    if not order.lines.exists():
        raise Unavailable
    for line in order.lines.select_related("product").order_by("id"):
        product = line.product
        if product.stock < line.quantity:
            raise Unavailable
        product.stock -= line.quantity
        product.save(update_fields=["stock"])
    order.status = "paid"
    order.save()
```

## C · Studio Calendar

请求头传字符串，主键是整数。半开区间允许首尾相接。统计时去掉已取消的记录。

### mocks/mock_c/views.py

```python
import json
from django.http import JsonResponse
from datetime import datetime
from lab.models import Member, Reservation


from .schedule import busy, summary


def endpoint(request):
    if request.method == "GET":
        return JsonResponse({"rooms": summary()})
    actor = request.headers.get("X-Member", "")
    if not actor.isdigit() or not Member.objects.filter(pk=actor).exists():
        return JsonResponse({}, status=401)
    data = json.loads(request.body)
    if request.method == "PATCH":
        booking = Reservation.objects.filter(pk=data.get("id")).first()
        if not booking:
            return JsonResponse({}, status=404)
        if booking.owner_id != int(actor):
            return JsonResponse({}, status=403)
        if booking.cancelled:
            return JsonResponse({}, status=409)
        booking.cancelled = True
        booking.save()
        return JsonResponse({"id": booking.pk})
    try:
        start, end = [datetime.fromisoformat(data[key]) for key in ("start", "end")]
    except (KeyError, ValueError, TypeError):
        return JsonResponse({}, status=400)
    if start.tzinfo is None or end.tzinfo is None or start >= end:
        return JsonResponse({}, status=400)
    if busy(data["room"], start, end):
        return JsonResponse({}, status=409)
    booking = Reservation.objects.create(owner_id=actor, room=data["room"], start=start, end=end)
    return JsonResponse({"id": booking.pk}, status=201)
```

### mocks/mock_c/schedule.py

```python
from django.db.models import Count
from lab.models import Reservation


def busy(room, start, end):
    return Reservation.objects.filter(
        room=room, cancelled=False, start__lt=end, end__gt=start
    ).exists()


def summary():
    rows = Reservation.objects.filter(cancelled=False).values("room").annotate(n=Count("id"))
    return {row["room"]: row["n"] for row in rows}
```
