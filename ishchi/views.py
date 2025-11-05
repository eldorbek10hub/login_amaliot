from django.shortcuts import render
from django.views.generic import CreateView, ListView
from .models import ishchi
from .form import ishchiForm


class AddIshchiView(CreateView):
    model = ishchi
    form_class = ishchiForm
    template_name = 'home.html'
    success_url = '/list/'

class ishchiListView(ListView):
    model = ishchi
    template_name = 'list.html'
    context_object_name = 'ishchilar'