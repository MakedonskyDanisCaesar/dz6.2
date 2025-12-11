from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action, api_view, permission_classes
from django.shortcuts import get_object_or_404
from .models import Pet, CustomUser
from .serializers import PetSerializer, UserSerializer

class PetViewSet(viewsets.ModelViewSet):
    queryset = Pet.objects.all().order_by('-created_at')
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def update(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        # allow if owner or admin
        if pet.owner == user or getattr(user, 'role', None) == 'admin':
            return super().update(request, *args, **kwargs)
        return Response({'detail':'Not allowed'}, status=status.HTTP_403_FORBIDDEN)

    def destroy(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        if pet.owner == user or getattr(user, 'role', None) == 'admin':
            return super().destroy(request, *args, **kwargs)
        return Response({'detail':'Not allowed'}, status=status.HTTP_403_FORBIDDEN)

# Simple registration view
from rest_framework.views import APIView

class RegisterView(APIView):
    permission_classes = []  # allow any to register

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
