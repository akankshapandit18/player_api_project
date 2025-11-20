
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Player
from .serializers import PlayerSerializer

# Create your views here.
@api_view(['GET'])
def get_all_players_api(request):
     db=Player.objects.all()
    #  print(db)
     serializer=PlayerSerializer(db,many=True)

     return Response(serializer.data)

@api_view(['POST'])
def insert_player_api(request):
     serializer=PlayerSerializer(data=request.data)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def insert_team_api(request):
     serializer=PlayerSerializer(data=request.data,many=True)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_player_api(request,p_id):
     try:
          obj=Player.objects.get(pk=p_id)
     except Player.DoesNotExist:
          return Response({"error":"We are under maintenance.Please try later"},
          status=status.HTTP_404_NOT_FOUND)
     serializer=PlayerSerializer(obj,data=request.data)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
def partial_update_player_api(request,p_id):
     obj=Player.objects.get(pk=p_id)
     serializer=PlayerSerializer(obj,data=request.data,partial=True)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_player_api(request,p_id):
     try:
          obj=Player.objects.get(pk=p_id)
     except Player.DoesNotExist:
          return Response({"error":"We are under maintenance.Please try later"},
          status=status.HTTP_404_NOT_FOUND)
     serializer=PlayerSerializer(obj,data=request.data)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# @api_view(['GET'])
# def get_one_player_api(request,p_id):
#      try:
#           obj=Player.objects.get(pk=p_id)
#      except Player.DoesNotExist:
#           return Response({"error":"Player not found"},
#           status=status.HTTP_404_NOT_FOUND)
#      serializer=PlayerSerializer(obj,data=request.data) 
#      if serializer.is_valid():
#           serializer.save()
#           return Response(serializer.data,status=status.HTTP_200_OK)
#      return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_one_player_api(request, p_id):
    try:
        player = Player.objects.get(pk=p_id)
        serializer = PlayerSerializer(player)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Player.DoesNotExist:
        return Response({"error": "Player not found"}, status=status.HTTP_404_NOT_FOUND)
    
@api_view(['GET'])
def get_player_by_runs_api(request,runs):
     players=players.objects.filter(runs_get=runs)
     serializer=PlayerSerializer(players,many=True)
     return Response(serializer.data,status=status.HTTP_200_OK)




     