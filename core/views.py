from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .serializers import CarSerializers
from .models import Car
from rest_framework.filters import SearchFilter, OrderingFilter

# Create your views here.

class CarViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializers
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'brand']
    ordering_fields = ['price', 'year']
    
    
    def get_queryset(self):
        queryset =  super().get_queryset()
        
        mileage_gte = self.request.query_params.get('mileage_gte')
        mileage_lte = self.request.query_params.get('mileage_lte')
        name = self.request.query_params.get('name')
        brand = self.request.query_params.get('brand')
        
        
        
        if mileage_lte:
            queryset = queryset.filter(mileage__lte = mileage_lte)
            
        if mileage_gte:
            queryset = queryset.filter(mileage__gte = mileage_gte)
            
        if name:
            queryset = queryset.filter(name__icontains = name)
            
        if brand:
            queryset = queryset.filter(brand__icontains = brand)
            
        return queryset
    
    
        
        
        