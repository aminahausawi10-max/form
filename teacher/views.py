from django.shortcuts import render,redirect
from . forms import Teacher_form

def teacher_create(request):
    if request. method == "POST":
        form = Teacher_form(request.POST)

        if form.is_valid():
            form.save()
            return redirect("teacher:teacher_create")

    else:
        form = Teacher_form()

    return render(request,"forms.html",{"form":form})

