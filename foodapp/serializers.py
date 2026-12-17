from rest_framework import serializers
from foodapp.models import OrderModel
from django.contrib.auth.models import User


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model=OrderModel
        fields="__all__"
        read_only_fields=["order_date"]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["username", "password", "email"]
        write_only=["password"]