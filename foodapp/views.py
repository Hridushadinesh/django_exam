from django.shortcuts import render,get_object_or_404
from django.contrib.auth.models import User
from foodapp.models import OrderModel
from foodapp.serializers import OrderSerializer,UserSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,DestroyAPIView,UpdateAPIView
from rest_framework import authentication,permissions

# Create your views here.


class UserRegisterView(CreateAPIView):
    serializer_class=UserSerializer

    def perform_create(self, serializer):
        User.objects.create_user(**serializer.validated_data)


class FoodCreateView(ListAPIView,CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=OrderSerializer
    queryset=OrderModel.objects.all()

class FoodRetrieveUpdate(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=OrderSerializer
    queryset=OrderModel.objects.all()

    def destroy(self, request, *args, **kwargs):
        order=self.get_object()
        order.delete()
        return Response("food deleted")
       