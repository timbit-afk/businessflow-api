from rest_framework import serializers

from .models import Customer


class CustomerSerializer(serializers.ModelSerializer):
    manager_name = serializers.CharField(
        source="manager.username",
        read_only=True
    )

    class Meta:
        model = Customer
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "company",
            "status",
            "notes",
            "manager",
            "manager_name",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "manager_name",
            "created_at",
            "updated_at",
        ]