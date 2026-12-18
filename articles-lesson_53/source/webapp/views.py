from http import HTTPStatus

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
import json
from django.http import JsonResponse
from django.http import HttpResponseRedirect, HttpResponseNotFound, Http404
from django.views import View

class Index(View):
    def get(self, request):
        return render(request, "index.html")

class Numbers(View):
    def numbers(self, request):
        data = json.loads(request.body)
        a = data.get("A")
        b = data.get("B")
        if isinstance(a, bool) or isinstance(b, bool):
            return None
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            return None
        return a, b

class Add(View):
    def post(self, request):
        data = self.numbers()
        if not data:
            return JsonResponse({"error": "Invalid data"}, status=HTTPStatus.BAD_REQUEST)
        a, b = data
        return JsonResponse({"answer": a + b}, HTTPStatus.OK)

class Subtract(View):
    def post(self, request):
        data = self.numbers()
        if not data:
            return JsonResponse({"error": "Invalid data"}, status=HTTPStatus.BAD_REQUEST)
        a, b = data
        return JsonResponse({"answer": a - b}, HTTPStatus.OK)

class Multiply(View):
    def post(self, request):
        data = self.numbers()
        if not data:
            return JsonResponse({"error": "Invalid data"}, status=HTTPStatus.BAD_REQUEST)
        a, b = data
        return JsonResponse({"answer": a * b}, HTTPStatus.OK)

class Divide(View):
    def post(self, request):
        data = self.numbers()
        if not data:
            return JsonResponse({"error": "Invalid data"}, status=HTTPStatus.BAD_REQUEST)
        a, b = data
        if b == 0:
            return JsonResponse({"error": "Division by zero"}, status=HTTPStatus.BAD_REQUEST)
        return JsonResponse({"answer": a / b}, HTTPStatus.OK)