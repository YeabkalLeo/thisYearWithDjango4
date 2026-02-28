from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .models import Match, Prediction


def home(request):
    matches = Match.objects.all().order_by("match_date")
    return render(request, "matches/home.html", {"matches": matches})


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "matches/register.html", {"form": form})


@login_required
def match_detail(request, pk):
    match = get_object_or_404(Match, pk=pk)
    user_prediction = Prediction.objects.filter(user=request.user, match=match).first()

    if request.method == "POST":
        outcome = request.POST.get("predicted_outcome")
        if outcome in ["HOME", "AWAY", "DRAW"]:
            Prediction.objects.update_or_create(
                user=request.user,
                match=match,
                defaults={"predicted_outcome": outcome},
            )
            return redirect("match_detail", pk=match.pk)

    return render(
        request,
        "matches/match_detail.html",
        {"match": match, "user_prediction": user_prediction},
    )


@login_required
def my_predictions(request):
    predictions = Prediction.objects.select_related("match").filter(user=request.user).order_by("-created_at")
    return render(request, "matches/my_predictions.html", {"predictions": predictions})
