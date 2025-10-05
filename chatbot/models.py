from django.db import models
import uuid

# Create your models here

# Existing University model
class University(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    contact_email = models.EmailField()
    website = models.URLField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name

# Existing Program model
class Program(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    degree = models.CharField(max_length=50)   # B.Tech, Diploma
    branch = models.CharField(max_length=100)
    duration = models.IntegerField()
    yearly_fee = models.DecimalField(max_digits=10, decimal_places=2)
    eligibility = models.TextField()

    def __str__(self):
        return f"{self.degree} {self.branch} - {self.university.name}"

# Existing Cutoff model
class Cutoff(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE)
    year = models.IntegerField()
    category = models.CharField(max_length=50)
    cutoff_rank = models.IntegerField()

    def __str__(self):
        return f"{self.program} ({self.year})"

# ✅ New Scholarship model
class Scholarship(models.Model):
    name = models.CharField(max_length=200)
    eligibility = models.TextField()
    benefits = models.TextField()
    last_date = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.name

# ✅ New AdmissionProcess model (must come AFTER University is defined!)
class AdmissionProcess(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    process = models.TextField()
    important_dates = models.TextField(null=True, blank=True)
    required_documents = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Admission - {self.university.name}"

# ✅ New Hostel Model
class Hostel(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    hostel_name = models.CharField(max_length=200)
    capacity = models.IntegerField()
    fee_per_year = models.DecimalField(max_digits=10, decimal_places=2)
    facilities = models.TextField()

    def __str__(self):
        return f"{self.hostel_name} - {self.university.name}"

# ✅ New Placement Model
class Placement(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    year = models.IntegerField()
    companies_visited = models.IntegerField()
    highest_package = models.CharField(max_length=50)
    average_package = models.CharField(max_length=50)
    placement_percentage = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"Placement {self.year} - {self.university.name}"


# User Regisration Model


class ChatUser(models.Model):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('parent', 'Parent'),
        ('other', 'Other'),
    )

    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    mobile = models.CharField(max_length=15)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    token = models.CharField(max_length=64, unique=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.token:
            self.token = uuid.uuid4().hex
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.mobile})"
