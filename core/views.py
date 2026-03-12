from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from django.shortcuts import render

from .models import Product, Inventory, Dealer, Order, OrderItem
from .serializers import ProductSerializer, InventorySerializer, DealerSerializer, OrderSerializer


# PRODUCT API
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


# DEALER API
class DealerViewSet(viewsets.ModelViewSet):
    queryset = Dealer.objects.all()
    serializer_class = DealerSerializer


# INVENTORY API
class InventoryViewSet(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer


# ORDER API
class OrderViewSet(viewsets.ModelViewSet):

    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def create(self, request):

        dealer_id = request.data.get("dealer")
        items = request.data.get("items", [])

        order = Order.objects.create(
            dealer_id=dealer_id,
            order_number=f"ORD-{Order.objects.count()+1}"
        )

        total = 0

        for item in items:

            product = Product.objects.get(id=item["product"])
            qty = item["quantity"]
            price = product.price

            line_total = qty * price

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                unit_price=price,
                line_total=line_total
            )

            total += line_total

        order.total_amount = total
        order.save()

        serializer = OrderSerializer(order)

        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):

        order = self.get_object()

        if order.status != "Draft":
            return Response({"error": "Only draft orders can be confirmed"}, status=400)

        with transaction.atomic():

            for item in order.items.all():

                inventory = Inventory.objects.get(product=item.product)

                if item.quantity > inventory.quantity:

                    return Response({
                        "error": f"Insufficient stock for {item.product.name}. Available: {inventory.quantity}, Requested: {item.quantity}"
                    }, status=400)

            for item in order.items.all():

                inventory = Inventory.objects.get(product=item.product)

                inventory.quantity -= item.quantity
                inventory.save()

        order.status = "Confirmed"
        order.save()

        return Response({"message": "Order confirmed successfully"})
    @action(detail=True, methods=['post'])
    def deliver(self, request, pk=None):

        order = self.get_object()

        if order.status != "Confirmed":
            return Response(
            {"error": "Only confirmed orders can be delivered"},
            status=400
        )

        order.status = "Delivered"
        order.save()

        return Response({"message": "Order delivered successfully"})
    from django.shortcuts import render

def products_ui(request):
    return render(request, "products.html")
def inventory_ui(request):
    return render(request, "inventory.html")
def orders_ui(request):
    return render(request, "orders.html")
from django.shortcuts import render

def dashboard(request):
    return render(request, "dashboard.html")