from rest_framework import serializers
from .models import CustomUser, Pet

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=6)

    class Meta:
        model = CustomUser
        fields = ('id','email','username','first_name','last_name','role','password')
        read_only_fields = ('role',)

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = CustomUser.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user

class PetSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = Pet
        fields = ('id','name','type','birth_date','owner','created_at')
        read_only_fields = ('owner','created_at')
