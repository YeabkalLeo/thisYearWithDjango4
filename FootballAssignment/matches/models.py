from django.contrib.auth.models import User
from django.db import models


class Match(models.Model):
    RESULT_CHOICES = [
        ("HOME", "Home Win"),
        ("AWAY", "Away Win"),
        ("DRAW", "Draw"),
    ]

    team_a_name = models.CharField(max_length=100)
    team_b_name = models.CharField(max_length=100)
    team_a_logo = models.ImageField(upload_to="team_logos/")
    team_b_logo = models.ImageField(upload_to="team_logos/")
    match_date = models.DateTimeField()
    result = models.CharField(max_length=5, choices=RESULT_CHOICES, blank=True, null=True)

    def __str__(self) -> str:
        return f"{self.team_a_name} vs {self.team_b_name}"


class Prediction(models.Model):
    OUTCOME_CHOICES = [
        ("HOME", "Home Win"),
        ("AWAY", "Away Win"),
        ("DRAW", "Draw"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="predictions")
    predicted_outcome = models.CharField(max_length=5, choices=OUTCOME_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "match")
