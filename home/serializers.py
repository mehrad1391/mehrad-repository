from rest_framework import serializers
from .models import Product, Order, OrderItem, Customer

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)

        total_quantity = 0
        total_price = 0
        seen_products = set()

        for item_data in items_data:
            product = item_data['product']
            quantity = item_data['quantity']
            price = product.price

            if product.id in seen_products:
                raise serializers.ValidationError(f"محصول {product.name} دوبار در سفارش آمده")
            seen_products.add(product.id)

            if product.stock < quantity:
                raise serializers.ValidationError(f"موجودی کافی برای {product.name} نیست")

            product.stock -= quantity
            product.save()

            OrderItem.objects.create(order=order, product=product, quantity=quantity, price=price)
            total_quantity += quantity
            total_price += price * quantity

        if total_quantity > 5:
            total_price *= 0.9

        order.total_price = total_price
        order.save()
        return order
    
    class Meta:
        model = Order
        fields = ['id', 'customer', 'ordered_at', 'items']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
        return order