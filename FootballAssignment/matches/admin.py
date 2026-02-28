from django.contrib import admin

from .models import Match, Prediction


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ("team_a_name", "team_b_name", "match_date", "result")
    list_filter = ("match_date", "result")


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ("user", "match", "predicted_outcome", "created_at")
    list_filter = ("predicted_outcome", "created_at")
