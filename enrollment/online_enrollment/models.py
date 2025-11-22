from django.db import models

class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name}"
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    lrn = models.CharField(max_length=100)
    student_id = models.CharField(max_length=100)
    gender = models.CharField()

    def __str__(self):
        return f"{self.name}"

class Education(models.Model):
    elementary = models.CharField(max_length=100)
    highschool = models.CharField(max_length=100)
    tertiary = models.CharField(max_length=100)
    achievements = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.elementary, self.highschool, self.tertiary}"

class Address(models.Model):
    street = models.CharField(max_length=100)
    baranggay = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    province = models.CharField(max_length=100)
    zip_code = models.IntegerField()

    def __str__(self):
        return f"{self.street, self.baranggay, self.city, self.province, self.zip_code}"

class Family(models.Model):
    mother_name = models.CharField(max_length=100)
    mother_contact = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    father_contact = models.CharField(max_length=100)
    guardian = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.mother_name, self.father_name}"

class Subject(models.Model):
    subject_code = models.CharField(max_length=100)
    subject_name = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    room = models.CharField(max_length=100)
    units = models.IntegerField()

    def __str__(self):
        return f"{self.subject_code}"