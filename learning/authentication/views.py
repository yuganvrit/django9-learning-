from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from rest_framework.decorators import api_view
from django.contrib.auth import authenticate, login as auth_login
from rest_framework.decorators import authentication_classes, permission_classes
from rest_framework.permissions import AllowAny
# Create your views here.
@api_view(['GET'])
def first_view(request):
    return JsonResponse({"message": "Hello World"})


@api_view(['GET'])
def second_view(request):
    return JsonResponse({"message": "Hello World from second view"})

@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    # Perform authentication logic here
    user = authenticate(request, username=username, password=password)
    if user is not None:
        auth_login(request, user)
        return JsonResponse({'message': 'Login successful'})
    else:
        return JsonResponse({'message': 'Invalid credentials'}, status=401)