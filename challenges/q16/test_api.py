from lab.models import Product
from . import views


def test_search():
    Product.objects.create(name="Lamp", stock=1)
    Product.objects.create(name="Kit", description="lamp and cable", stock=2)
    Product.objects.create(name="Lamp case", description="lamp", stock=0)
    assert views.search("LAMP") == ["Lamp", "Kit"]


def test_both_fields():
    Product.objects.create(name="Cup", description="Cup", stock=1)
    assert views.search("cup") == ["Cup"]
