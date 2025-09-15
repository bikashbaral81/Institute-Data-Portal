from django.db import models
from django.shortcuts import redirect, render

# Create your models here.

#1
class Biodata(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
#2
class Student(models.Model):    
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    roll_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name

#3
class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    department = models.CharField(max_length=50)
    joining_date = models.DateField()
    is_permanent = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

#4
class Product(models.Model):
    name = models.CharField(max_length=100)
    author = models.TextField(default=None)
    price = models.DecimalField(max_digits=10, decimal_places=2,default=None)
    stock = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return self.name
    
#5
class Coustmer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    joinging_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return f"{self.first_name} {self.last_name}"
    
#6

class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in hours")
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return self.name
    

def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        dob = request.POST.get("dob")

        print("\n name=", name)
        print("\n age=", age)
        print("\n gender=", gender)
        print("\n dob=", dob)

        Student.objects.create(
            name=name,
            age=age,
            gender=gender,
            dob=dob
        )

        return redirect('studentdetails')  # Redirect to student details page after submission
    print("get method called") # Redirect to the same page after submission
    return render(request,"form.html")

def update_student(request, id):
    student_data= Student.objects.filter(id=id).first()
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        dob = request.POST.get("dob")

        student_data.name = name
        student_data.age = age
        student_data.gender = gender
        student_data.dob = dob
        student_data.save()

        return redirect('studentdetails')
    print("get method called")  # Redirect to the same page after submission
    context = {
        "student_data": student_data,
    }
    return render(request, "upadate.html", context)



# def homepage(request):
#     return HttpResponse("hiii")
# def about(request):
#     return HttpResponse("this is about page")
# def contact(request):
#     return HttpResponse("this is contact page")
