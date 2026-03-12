from rest_framework import serializers
from .models import Product, Inventory, Dealer, Order, OrderItem


class ProductSerializer(serializers.ModelSerializer):

    stock = serializers.IntegerField(source="inventory.quantity", read_only=True)

    class Meta:
        model = Product
        fields = ['id','name','sku','price','stock','created_at','updated_at']


class InventorySerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = Inventory
        fields = ['id','product','product_name','quantity','updated_at']


class DealerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Dealer
        fields = '__all__'


class OrderItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = OrderItem
        fields = ['id','product','quantity','unit_price','line_total']
        read_only_fields = ['unit_price','line_total']


class OrderSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ['id','order_number','dealer','status','total_amount','items','created_at']
        read_only_fields = ['order_number','status','total_amount']