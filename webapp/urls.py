from django.urls import path
from .views import health, index, populate_step

urlpatterns = [
    path('', index, name='index'),
    path('healthz/', health, name='health'),
    path('populate-step/', populate_step, name='populate_step'),
]
