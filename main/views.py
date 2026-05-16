from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import *

from main.models import Actor
from .serializers import *


class HelloAPIView(APIView):
    def get(self, request):
        data = {
            "message": "Hello World"
        }
        return Response(data)


class ActorsAPIView(APIView):
    def get(self, request):
        actors = Actor.objects.all()
        serializer = ActorSerializer(actors, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ActorSerializer(data=request.data)
        if serializer.is_valid():
            Actor.objects.create(
                name=serializer.validated_data['name'],
                country=serializer.validated_data['country'],
                gender=serializer.validated_data['gender'],
                birth_date=serializer.validated_data['birth_date'],
            )
            response = {
                "message": "Actor created successfully!",
                "data": serializer.data,
            }
            return Response(response, status=HTTP_201_CREATED)
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)


class MoviesAPIView(APIView):
    def get(self, request):
        serializer = MovieSerializer(Movie.objects.all(), many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            response = {
                "message": "Movie created successfully!",
            }
            return Response(response, status=HTTP_201_CREATED)
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

