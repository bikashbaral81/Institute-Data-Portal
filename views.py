# from django.http import HttpResponse

from django.shortcuts import render
from .models import Biodata,Student,Product,Employee,Coustmer,Course
# Create your views here.

def homepage(request):
    return render(request,"home.html")

def userdetails(request):

    # Fetching all data from the models
    # and printing them to the console for debugging purposes

    student_data = Student.objects.all()
    print("\n student_data = ",student_data)

    biodata_data = Biodata.objects.all()
    print("\n biodata_data = ",biodata_data)

    employee_data = Employee.objects.all()
    print("\n employee_data = ",employee_data)

    product_data = Product.objects.all()
    print("\n product_data = ",product_data)

    costumer_data = Coustmer.objects.all()
    print("\n costumer_data = ",costumer_data)

    course_data = Course.objects.all()
    print("\n course_data = ",course_data)

    # for i in product_data:
    #     print(i.name,i.stock)


    context={
        "biodata_details":biodata_data,
        "student_details":student_data,
        "product_details":product_data,
        "employee_details":employee_data,
        "costumer_details":costumer_data,   
        "course_details":course_data,
    }
    return render(request,"userdetails.html",context)


