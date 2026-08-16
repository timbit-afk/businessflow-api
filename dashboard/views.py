from django.db import models
from django.db.models import Sum
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from customers.models import Customer
from orders.models import Order
from products.models import Product


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        total_customers = Customer.objects.count()

        total_products = Product.objects.count()

        total_orders = Order.objects.count()

        total_revenue = (
            Order.objects
            .filter(status="completed")
            .aggregate(
                total=Sum("total_price")
            )["total"]
            or 0
        )

        low_stock_products = Product.objects.filter(
            quantity__lte=models.F("min_quantity"),
            is_active=True,
        ).count()

        pending_orders = Order.objects.filter(
            status="pending"
        ).count()

        processing_orders = Order.objects.filter(
            status="processing"
        ).count()

        completed_orders = Order.objects.filter(
            status="completed"
        ).count()

        cancelled_orders = Order.objects.filter(
            status="cancelled"
        ).count()

        return Response({
            "total_customers": total_customers,
            "total_products": total_products,
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "low_stock_products": low_stock_products,
            "pending_orders": pending_orders,
            "processing_orders": processing_orders,
            "completed_orders": completed_orders,
            "cancelled_orders": cancelled_orders,
        })