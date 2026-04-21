from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Station_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    email=models.CharField(max_length=100)
    latitude=models.FloatField()
    longitude=models.FloatField()
    proof=models.FileField()
    type=models.CharField(max_length=100)

class User_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    latitude=models.FloatField()
    longitude=models.FloatField()
    photo=models.FileField()
    phone=models.BigIntegerField()

class ServiceCenterTable(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    type=models.CharField(max_length=100)
    latitude=models.FloatField()
    longitude=models.FloatField()
    photo=models.FileField()



class Complaint_table_station(models.Model):
    USER=models.ForeignKey(User_table,on_delete=models.CASCADE)
    STATION=models.ForeignKey(Station_table,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    date=models.DateField()
    reply=models.CharField(max_length=200)

class App_complaint_table(models.Model):
    USER=models.ForeignKey(User_table,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=200)
    date = models.DateField()
    reply = models.CharField(max_length=200)

class Feedback_table(models.Model):
    USER = models.ForeignKey(User_table, on_delete=models.CASCADE)
    feedback = models.CharField(max_length=200)
    rating=models.FloatField()
    date = models.DateField()

class Slot_table(models.Model):
    STATION = models.ForeignKey(Station_table, on_delete=models.CASCADE)
    fromtime=models.TimeField()
    totime=models.TimeField()
    date = models.DateField()
    status=models.CharField(max_length=100)
    amount=models.IntegerField()



class Booking_table(models.Model):
    SLOT= models.ForeignKey(Slot_table, on_delete=models.CASCADE)
    USER = models.ForeignKey(User_table, on_delete=models.CASCADE)
    date = models.DateField()
    to_date = models.DateField()
    status=models.CharField(max_length=100)

class Booking_payment(models.Model):
    BOOKING=models.ForeignKey(Booking_table, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100)
    amount=models.IntegerField()

class Service_table(models.Model):
    SERVICE = models.ForeignKey(ServiceCenterTable, on_delete=models.CASCADE)
    type=models.CharField(max_length=100)
    details=models.CharField(max_length=1000)
    price=models.IntegerField()
    name=models.CharField(max_length=100)

class Service_request_table(models.Model):
    SERVICE_NAME = models.ForeignKey(Service_table, on_delete=models.CASCADE)
    date = models.DateField()
    USER = models.ForeignKey(User_table, on_delete=models.CASCADE)
    status = models.CharField(max_length=100)

class Payment_service(models.Model):
    SERVICE_REQUEST = models.ForeignKey(Service_request_table, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100)
    amount = models.IntegerField()

class Parking_table(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    idproof = models.FileField()
    status=models.CharField(max_length=200)

class Parking_slot(models.Model):
    PARKING = models.ForeignKey(Parking_table, on_delete=models.CASCADE)
    fromtime = models.TimeField()
    totime = models.TimeField()
    date = models.DateField()
    status = models.CharField(max_length=100)
    amount = models.IntegerField()

class Parking_slot_booking(models.Model):
    PARKING_SLOT= models.ForeignKey(Parking_slot, on_delete=models.CASCADE)
    USER = models.ForeignKey(User_table, on_delete=models.CASCADE)
    date = models.DateField()
    to_date = models.DateField()
    status = models.CharField(max_length=100)

class Vehicle_table(models.Model):
    vehicle_name=models.CharField(max_length=100)
    vehicle_no=models.CharField(max_length=100)
    photo=models.FileField()
    USER = models.ForeignKey(User_table, on_delete=models.CASCADE) 
    vehicle_type=models.CharField(max_length=100)

class relay_services(models.Model):
    STATION = models.ForeignKey(Station_table, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=200)
    photo = models.FileField()
    timing=models.CharField(max_length=200)
    description = models.CharField(max_length=900)

class RelayNotifications(models.Model):
    STATION = models.ForeignKey(Station_table, on_delete=models.CASCADE)
    notification=models.CharField(max_length=400)
    date = models.DateField()


class service_feedbacks(models.Model):
    SERVICE=models.ForeignKey(Service_table,on_delete=models.CASCADE)
    USER = models.ForeignKey(User_table, on_delete=models.CASCADE)
    feedbacks=models.TextField()
    reply=models.TextField(null=True)
    rating=models.FloatField(default=0)
    date=models.DateField(auto_now_add=True)

