from django.db import models

class LostCar(models.Model):
    owner_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)
    car_name = models.CharField(max_length=100)
    car_number = models.CharField(max_length=20)
    engine_number = models.CharField(max_length=50)
    chasis_number = models.CharField(max_length=50)
    rto_authority = models.CharField(max_length=100)
    rc_registration = models.CharField(max_length=50)
    color = models.CharField(max_length=30)
    missing_date = models.DateField()
    last_seen = models.CharField(max_length=200)
    details = models.TextField(blank=True, null=True)
    car_image = models.ImageField(upload_to='lost_cars/')
    is_approved = models.BooleanField(default=False)
    pending_update = models.BooleanField(default=False)  # ✅ mark if user edited something awaiting approval
    temp_data = models.JSONField(blank=True, null=True)  # ✅ store unapproved edits temporarily


    def __str__(self):
        return f"{self.owner_name} - {self.car_number}"
