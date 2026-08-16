from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Order
from .serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "status",
    ]

    search_fields = [
        "user__username",
    ]

    ordering_fields = [
        "created_at",
        "updated_at",
        "total_price",
    ]

    ordering = [
        "-created_at",
    ]

    def get_queryset(self):
        user = self.request.user

        queryset = Order.objects.select_related(
            "user"
        ).prefetch_related(
            "items__product"
        )

        if user.is_superuser:
            return queryset.all()

        return queryset.filter(
            user=user
        )

    @action(
        detail=True,
        methods=["patch"],
        url_path="status",
    )
    def change_status(self, request, pk=None):
        order = self.get_object()

        new_status = request.data.get("status")

        allowed_statuses = {
            "pending",
            "processing",
            "completed",
            "cancelled",
        }

        if new_status not in allowed_statuses:
            return Response(
                {
                    "detail": (
                        "Недопустимый статус. "
                        "Используйте: pending, processing, "
                        "completed или cancelled."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if order.status == "completed":
            return Response(
                {
                    "detail": "Завершённый заказ нельзя изменить."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if order.status == "cancelled":
            return Response(
                {
                    "detail": "Отменённый заказ нельзя изменить."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        order.status = new_status
        order.save(
            update_fields=[
                "status",
                "updated_at",
            ]
        )

        return Response(
            OrderSerializer(
                order,
                context={"request": request},
            ).data
        )