from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Pet
from .serializers import PetSerializer

class PetViewSet(viewsets.ModelViewSet):
   
    serializer_class = PetSerializer
    queryset = Pet.objects.all()

    # 1. GET: список + ФИЛЬТРЫ
    def get_queryset(self):
        qs = super().get_queryset()
        species = self.request.query_params.get('species')

        if species:
            qs = qs.filter(species=species)
        return qs

    # 2. POST: создание ОДНОГО или ГРУППЫ ресурсов
    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # 3. PATCH: обновление ОДНОГО или ГРУППЫ ресурсов
    def partial_update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Pet.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, partial=True, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    # 4. DELETE: удаление ГРУППЫ ресурсов
    @action(detail=False, methods=['delete'])
    def batch_delete(self, request):
        ids = request.query_params.get('ids')
        if not ids:
            return Response(
                {'error': 'Передайте параметр ids, например ?ids=1,2,3'},
                status=status.HTTP_400_BAD_REQUEST
            )
        ids_list = [int(pk) for pk in ids.split(',')]
        Pet.objects.filter(pk__in=ids_list).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)