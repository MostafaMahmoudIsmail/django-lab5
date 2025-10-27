
from rest_framework import serializers
from django.contrib.auth.models import User

from books.models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta : 
        model = Book
        fields = '__all__'


class UserRegisterSerializer(serializers.ModelSerializer):
    
    class Meta : 
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data) : 
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        return user

