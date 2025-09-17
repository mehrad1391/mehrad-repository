import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from home.models import Product, Customer, Order, OrderItem

def list_products():
    for p in Product.objects.all():
        print(f"{p.id}: {p.name} - {p.price}$ stock:{p.stock}")

def create_order():
    customer_id = int(input("Customer ID: "))
    product_id = int(input("product id: "))
    quantity = int(input("stock: "))

    customer = Customer.objects.get(id=customer_id)
    product = Product.objects.get(id=product_id)

    if product.stock < quantity:
        print("Insufficient inventory")
        return

    order = Order.objects.create(customer=customer)
    OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)
    product.stock -= quantity
    product.save()
    print("The order was placed")


list_products()
create_order()