from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("reset/", auth_views.PasswordResetView.as_view()),
    path("reset/done/", auth_views.PasswordResetDoneView.as_view()),
    path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view()),
]
