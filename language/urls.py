from django.urls import path

from accounts.decorators import public_if_courses_open
from .config import PAGE_CONFIG
from .views import MarkdownPageView

urlpatterns = [
    path(f"{key}/", public_if_courses_open(MarkdownPageView.as_view(key=key)), name=key)
    for key in PAGE_CONFIG
]
