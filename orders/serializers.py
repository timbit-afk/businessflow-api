from django.db import transaction
from rest_framework import serializers

from .models import Order, OrderItem
from products.models import Product


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(
        source="product.name",
        read_only=True
    )

    class Meta:
        model = OrderItem
        fields = [
            "id",
            "product",
            "product_name",
            "quantity",
            "price",
            "total_price",
        ]

        read_only_fields = [
            "id",
            "product_name",
            "price",
            "total_price",
        ]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(
        many=True
    )

    class Meta:
        model = Order
        fields = [
            "id",
            "user",
            "status",
            "total_price",
            "items",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "user",
            "total_price",
            "created_at",
            "updated_at",
        ]

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items")

        user = self.context["request"].user

        order = Order.objects.create(
            user=user,
            **validated_data
        )

        total_price = 0

        for item_data in items_data:
            product = item_data["product"]
            quantity = item_data["quantity"]

            if not product.is_active:
                raise serializers.ValidationError(
                    f"Товар '{product.name}' недоступен."
                )

            if product.quantity < quantity:
                raise serializers.ValidationError(
                    f"Недостаточно товара '{product.name}'. "
                    f"Доступно: {product.quantity}."
                )

            price = product.price

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=price,
            )

            product.quantity -= quantity
            product.save(
                update_fields=["quantity"]
            )

            total_price += price * quantity

        order.total_price = total_price

        order.save(
            update_fields=["total_price"]
        )

        return order