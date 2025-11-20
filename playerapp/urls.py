from django.urls import path
from .views import *



urlpatterns = [
    path('get-all-players/', get_all_players_api),
    path('insert-player/', insert_player_api),
    path('insert-team/', insert_team_api),
    path('update-player/<int:p_id>/', update_player_api),
    path('partial-update-player/<int:p_id>/', partial_update_player_api),
    path('delete-player/<int:p_id>/', delete_player_api),
    path('get-one-player/<int:p_id>/', get_one_player_api),
    path('get-player-by-runs/', get_player_by_runs_api)
]