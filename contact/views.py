from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Contact
import json


def contact(request):
    return render(request,'contact.html')

@csrf_exempt
def contact_list(request):
    if request.method == "GET":
        contact = list(Contact.objects.all().values())
        return JsonResponse(contact, safe=False)
    elif request.method == "POST":
        data=json.loads(request.body)
        contact = Contact.objects.create(
            name=data.get('name'),
            email=data.get('email'),
            phone=data.get('phone'),
            message=data.get('message')

        )
        return JsonResponse({'message': 'Contact added successfully'})