
from rest_framework import viewsets, generics, permissions

from restaurants.models import Category, Dish
from restaurants import serializers, paginators


class CategoryView(viewsets.ViewSet, generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = serializers.CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

class DishView(viewsets.ViewSet, generics.ListAPIView):
    queryset = Dish.objects.filter()
    serializer_class =serializers.DishSerializer
    pagination_class = paginators.DishPaginator

    def get_queryset(self):
        query=self.queryset

        q=self.request.query_params.get('q')
        if q:
            query=query.filter(names__icontains=q)
        dish_id=self.request.query_params.get('dish_id')
        if dish_id:
            query=query.filter(dish_id=dish_id)
        return query
