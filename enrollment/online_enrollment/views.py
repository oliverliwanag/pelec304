from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Student, Education, Address, Family, Subject
from .forms import RegisterForm, LoginForm, StudentForm, AddressForm, EducationForm, FamilyForm, SubjectForm

def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_user(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('students')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'students.html')


def students(request):
    students = Student.objects.all().values()
    return render(request, 'students.html', {'students':students})

def add_student(request):
    students = Student.objects.all().values()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_address')
    else:
        form = StudentForm()
    return render(request, 'students_form.html', {'form': form})

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('students')
    return render(request, 'students_form.html', {'form': form})


def address(request):
    address = Address.objects.all().values()
    return render(request, 'address.html', {'address':address})

def add_address(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_education')
    else:
        form = AddressForm()
    return render(request, 'address_form.html', {'form': form})

def edit_address(request, id):
    address = get_object_or_404(Address, id=id)
    form = AddressForm(request.POST or None, instance=address)
    if form.is_valid():
        form.save()
        return redirect('address')
    return render(request, 'address_form.html', {'form': form})


def education(request):
    education = Education.objects.all().values()
    return render(request, 'education.html', {'education':education})

def add_education(request):
    if request.method == 'POST':
        form = EducationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_family')
    else:
        form = EducationForm()
    return render(request, 'education_form.html', {'form': form})

def edit_education(request, id):
    education = get_object_or_404(Education, id=id)
    form = EducationForm(request.POST or None, instance=education)
    if form.is_valid():
        form.save()
        return redirect('education')
    return render(request, 'education_form.html', {'form': form})


def family(request):
    family = Family.objects.all().values()
    return render(request, 'family.html', {'family':family})

def add_family(request):
    if request.method == 'POST':
        form = FamilyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_subject')
    else:
        form = FamilyForm()
    return render(request, 'family_form.html', {'form': form})

def edit_family(request, id):
    family = get_object_or_404(Family, id=id)
    form = FamilyForm(request.POST or None, instance=family)
    if form.is_valid():
        form.save()
        return redirect('family')
    return render(request, 'family_form.html', {'form': form})


def subjects(request):
    subjects = Subject.objects.all().values()
    return render(request, 'subjects.html', {'subjects':subjects})

def add_subject(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = SubjectForm()
    return render(request, 'subject_form.html', {'form': form})

def edit_subject(request, id):
    subject = get_object_or_404(Subject, id=id)
    form = SubjectForm(request.POST or None, instance=subject)
    if form.is_valid():
        form.save()
        return redirect('subject')
    return render(request, 'subject_form.html', {'form': form})