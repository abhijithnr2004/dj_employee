from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Employee
from json import loads


@method_decorator(csrf_exempt,name="dispatch")
class EmployeeCreateListView(View) :

    def get(self,request,*args,**kwargs):

        data = list(Employee.objects.values())

        return JsonResponse({"data" : data , "status" : "200 ok"})
    
    def post(self,request,*args,**kwargs) :

        data = loads(request.body)

        Employee.objects.create(
            id = data.get("id"),
            name = data.get("name"),
            department = data.get("department"),
            salary = data.get("salary"),
            location = data.get("location"),
            experience = data.get("experience"),
            age = data.get("age"),
            email = data.get("email"),
            phone = data.get("phone"),
        )
    
        return JsonResponse({"data": data,"message" : "data inserted"})



