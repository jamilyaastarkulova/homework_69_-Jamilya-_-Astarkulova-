from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.http import json, JsonResponse
from django.http import HttpResponseRedirect, HttpResponseNotFound, Http404

def index_view(request):
    context = {
        'articles': Article.objects.all()
    }
    return render(request, 'index.html', context)

class Numbers(View):
    def get(self, request, *args, **kwargs):
        fields = (first_num, second_num)
        numbers = Number.objects.values(*fields)
        return JsonResponse(list(numbers), safe=False)

    def