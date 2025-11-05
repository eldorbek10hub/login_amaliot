from django.urls import path
from .views import *


urlpatterns = [
    path('add/', AddIshchiView.as_view(), name='add_employee'),
    path('list/', ishchiListView.as_view(), name='employee_list'),
]