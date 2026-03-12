from .views import products_ui, inventory_ui, orders_ui
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import dashboard

from .views import ProductViewSet, DealerViewSet, OrderViewSet, InventoryViewSet

router = DefaultRouter()

router.register('products', ProductViewSet)
router.register('dealers', DealerViewSet)
router.register('orders', OrderViewSet)
router.register('inventory', InventoryViewSet)

urlpatterns = [

    path("dashboard/", dashboard),

    path("products-ui/", products_ui),
    path("inventory-ui/", inventory_ui),
    path("orders-ui/", orders_ui),

    path("api/", include(router.urls)),

]