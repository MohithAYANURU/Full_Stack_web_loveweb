from django.urls import path
from .views import MemoryList

urlpatterns = [
    path('memories/', MemoryList.as_view(), name='memory-list')]