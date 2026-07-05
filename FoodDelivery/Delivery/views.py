from django.shortcuts import render
from .serializers import * 
from .models import * 
from  rest_framework.viewsets import ModelViewSet
from rest_framework import generics,status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# Create your views here.

class Categoryviewset(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer 
    print(queryset)

class MenuItemViewset(ModelViewSet):
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        return MenuItem.objects.all() 

class OrderListView(generics.ListCreateAPIView):    
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user)

    def perform_create(self, serializer):
        serializer.save(
            customer=self.request.user,
            customer_name=self.request.user.username
        )

    def handle_exception(self, exc):
        response = super().handle_exception(exc)

        if response is not None and response.status_code == 401:
            response.data = {
                "message": "Authentication credentials were not provided."
            }

        return response

class OrderRUD(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    
