from datetime import datetime

from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, login, update_session_auth_hash
from django.db.models import Avg, Count
from django.http.response import JsonResponse
from django.shortcuts import render, redirect
from myapp.blockchain.blockchain_helper import contract, w3


# Create your views here.
from myapp.models import *


def login_get(request):
    return render(request,'login.html')


def login_post(request):
    if request.method=="POST":
        username=request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request,username=username,password=password)
        if user is not None:
            if user.groups.filter(name="admin").exists():
                login(request,user)
                return redirect('/myapp/admin_home/')
            elif user.groups.filter(name="parking").exists():
                ob=Parking_table.objects.get(LOGIN__id=user.id)
                if ob.status=="Accepted":
                    login(request, user)
                    return redirect('/myapp/parking_home/')
                else:
                    messages.info(request,"You are not authorized to access this page.")
                    return redirect('/myapp/login_get/')
            elif user.groups.filter(name="relay station").exists():
                login(request,user)
                return redirect('/myapp/relay_station_relay_station_home/')
            elif user.groups.filter(name="station").exists():
                login(request, user)
                return redirect('/myapp/station_station_home/')
            elif user.groups.filter(name="service").exists():
                login(request,user)
                return redirect('/myapp/ServiceHome/')
            else:
                messages.warning(request,"Username or password is incorrect.")
                return redirect('/myapp/login_get/')
        messages.warning(request, "Username or password is incorrect.")
        return redirect('/myapp/login_get/')


def admin_add_station(request):
    return render(request,'admin/add station.html')

def admin_edit_station(request,id):
    ob=Station_table.objects.get(id=id)
    request.session['eid']=id
    return render(request,'admin/edit station.html',{'data':ob})


def edit_station_post(request):
    name=request.POST['Name']
    place=request.POST['Place']
    phone=request.POST['Phone_no']
    email=request.POST['Email']
    latitude=request.POST['Latitude']
    longitude=request.POST['Longitude']

    ob=Station_table.objects.get(id=request.session['eid'])
    if 'Proof' in request.FILES:
        proof = request.FILES['Proof']
        print(proof)
        ob.proof = proof
        ob.save()

    ob.name=name
    ob.place=place
    ob.phone=phone
    ob.email=email
    ob.latitude=latitude
    ob.longitude=longitude
    ob.save()
    return redirect('/myapp/admin_managestation/')

def delete_station(request,id):
    ob=Station_table.objects.get(id=id)
    ob.LOGIN.delete()
    return redirect('/myapp/admin_managestation/')


def add_station_post(request):
    name=request.POST['Name']
    place=request.POST['Place']
    phone=request.POST['Phone_no']
    email=request.POST['Email']
    latitude=request.POST['Latitude']
    longitude=request.POST['Longitude']
    proof=request.FILES['Proof']
    password=request.POST['Password']
    username=request.POST['Username']
    type=request.POST['type']
    ob=Station_table()

    if type == 'station':
        user=User.objects.create(username=username,password=make_password(password))
        user.save()
        user.groups.add(Group.objects.get(name='station'))
        ob.LOGIN = user

    else:
        user = User.objects.create(username=username, password=make_password(password))
        user.save()
        user.groups.add(Group.objects.get(name='relay station'))
        ob.LOGIN = user

    ob.name=name
    ob.place=place
    ob.phone=phone
    ob.email=email
    ob.latitude=latitude
    ob.longitude=longitude
    ob.type=type
    ob.proof=proof
    ob.save()
    return redirect('/myapp/admin_managestation/')



def admin_change_password(request):
    return render(request,'admin/change password.html')

def change_password_post(request):
    current_password = request.POST.get('currentPassword')
    new_password = request.POST.get('confirmPassword')
    user = request.user
    if not user.check_password(current_password):
        messages.error(request,"current password is incorrect.")
        return redirect('/myapp/admin_change_password/')
    user.set_password(new_password)
    user.save()
    update_session_auth_hash(request,user)
    return redirect('/myapp/login_get/')





def admin_new(request):
    return render(request,'admin/index.html')




def admin_managestation(request):
    ob=Station_table.objects.all
    return render(request,'admin/managestation.html',{'data':ob})
def admin_send_reply(request):
    return render(request,'admin/send reply.html')
def admin_verify_parking(request):
    a=Parking_table.objects.all()
    return render(request,'admin/verify parking.html',{'data':a})

def AcceptParking(request,id):
    ob=Parking_table.objects.get(id=id)
    ob.status='Accepted'
    ob.save()
    return redirect('/myapp/admin_verify_parking/')

def RejectParking(request,id):
    ob=Parking_table.objects.get(id=id)
    ob.status='Rejected'
    ob.save()
    return redirect('/myapp/admin_verify_parking/')


from myapp.blockchain.read_booking import get_all_blockchain_bookings
from myapp.models import Parking_slot_booking

def admin_view_book(request):
    filter_type = request.GET.get('type', 'ev')

    if filter_type == 'parking':
        bookings = Parking_slot_booking.objects.all().order_by('-date')

    else:
        bookings = get_all_blockchain_bookings()
        filter_type = 'ev'

    context = {
        'data': bookings,
        'filter_type': filter_type
    }
    return render(request, 'admin/view book.html', context)


def admin_view_complaint(request):
    a=App_complaint_table.objects.all()
    return render(request,'admin/view complaint.html',{'data':a})
def ReplyComplaint(request,id):
    ob=App_complaint_table.objects.get(id=id)
    ob.reply=request.POST['reply']
    ob.save()
    return redirect('/myapp/admin_view_complaint/')

def admin_view_feedback(request):
    a=Feedback_table.objects.all()
    return render(request,'admin/view feedback.html',{'data':a})

def admin_view_user(request):
    a = User_table.objects.all()
    return render(request,'admin/view user.html',{'data':a})

def admin_home(request):
    return render(request,'admin/adminindex.html')

def ManageServices(request):
    if request.method == 'POST':
        name=request.POST['name']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        latitude=request.POST['latitude']
        longitude=request.POST['longitude']
        type=request.POST['type']
        photo=request.FILES['photo']
        username=request.POST['username']
        password=request.POST['password']
        ob=ServiceCenterTable()
        ob.name=name
        ob.place=place
        ob.phone=phone
        ob.email=email
        ob.latitude=latitude
        ob.longitude=longitude
        ob.type=type
        ob.photo=photo
        if User.objects.filter(username=username).exists():
            messages.error(request,"User with this username already exists.")
            return redirect('/myapp/ManageServices/')
        user=User.objects.create(username=username,password=make_password(password),email=email)
        user.save()
        user.groups.add(Group.objects.get(name='service'))
        ob.LOGIN=user
        ob.save()
        return redirect('/myapp/ManageServices/')
    ob=ServiceCenterTable.objects.all()
    return render(request,'admin/manage_services.html',{'data':ob})

def EditServiceCenter(request,id):
    name = request.POST['name']
    place = request.POST['place']
    phone = request.POST['phone']
    email = request.POST['email']
    latitude = request.POST['latitude']
    longitude = request.POST['longitude']
    type = request.POST['type']
    ob = ServiceCenterTable.objects.get(id=id)
    ob.name = name
    ob.place = place
    ob.phone = phone
    ob.email = email
    ob.latitude = latitude
    ob.longitude = longitude
    ob.type = type
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        ob.photo = photo
    ob.save()
    return redirect('/myapp/ManageServices/')

def RemoveServiceCenter(request,id):
    ob = ServiceCenterTable.objects.get(id=id)
    User.objects.get(id=ob.LOGIN.id).delete()
    return redirect('/myapp/ManageServices/')

#####################

def parking_add_parking_slot(request):
    return render(request,'parking/add parking slot.html')

def add_parking_post(request):
    from_time=request.POST['from_time']
    to_time=request.POST['to_time']
    amount=request.POST['amount']


    ob=Parking_slot()
    ob.fromtime=from_time
    ob.totime=to_time
    ob.date=datetime.today()
    ob.status='available'
    ob.amount=amount
    ob.PARKING=Parking_table.objects.get(LOGIN_id=request.user.id)
    ob.save()
    return redirect('/myapp/parking_manage_parking_slot/')


def parking_home(request):
    return render(request,'parking/parking_home.html')

def parking_manage_parking_slot(request):
    ob=Parking_slot.objects.all()
    return render(request,'parking/manage parking slot.html',{"val":ob})

def parking_register(request):
    return render(request,'parking/register.html')

def parking_register_post(request):
    parking_name=request.POST['Name']
    place=request.POST['Place']
    phone_Number=request.POST['Phone_no']
    Email=request.POST['Email']
    Username=request.POST['Username']
    Password=request.POST['Password']
    Proof=request.FILES['Proof']
    Latitude=request.POST['Latitude']
    Longitude=request.POST['Longitude']


    ob=Parking_table()
    ob.name=parking_name
    ob.place=place
    ob.phone=phone_Number
    ob.email=Email
    ob.idproof=Proof
    ob.status='pending'

    user = User.objects.create(username=Username, password=make_password(Password))
    user.save()
    user.groups.add(Group.objects.get(name='parking'))
    ob.LOGIN = user
    ob.latitude=Latitude
    ob.longitude=Longitude
    ob.save()
    return redirect('/myapp/login_get/')


def parking_verify_booking(request):
    a = Parking_slot_booking.objects.filter(PARKING_SLOT__PARKING__LOGIN__id=request.user.id)
    return render(request, 'parking/verify booking.html', {'data': a})

def accept_parking_booking(request,id):
    ob=Parking_slot_booking.objects.get(id=id)
    ob.status='approved'
    ob.save()

    return redirect('/myapp/parking_verify_booking/')

def reject_parking_booking(request,id):
    ob=Parking_slot_booking.objects.get(id=id)
    ob.status='rejected'
    ob.save()
    return redirect('/myapp/parking_verify_booking/')

def update_status(request,id):
    request.session['pid']=id
    return render(request,'parking/update status.html')

def update_status_post(request):
    status=request.POST['status']
    ob=Parking_slot.objects.get(id= request.session['pid'])
    ob.status = status
    ob.save()
    return redirect("/myapp/parking_manage_parking_slot/")



def delete_parking_manage_parking_slot(request,id):
    ob=Parking_slot.objects.get(id=id)
    ob.delete()
    return redirect("/myapp/parking_manage_parking_slot/")



def relay_station_change_password(request):
    return render(request,'relay station/change password.html')

def relay_change_password_post(request):
    current_password = request.POST.get('current_password')
    new_password = request.POST.get('new_password')
    print(current_password)
    user = request.user
    if not user.check_password(current_password):
        print("qwertyui")
        messages.error(request,"current password is incorrect.")
        return redirect('/myapp/relay_station_change_password/')
    user.set_password(new_password)
    user.save()
    update_session_auth_hash(request,user)
    messages.success(request,"password changed successfully.")
    return redirect('/myapp/login_get/')


def relay_station_manage_slot(request):
    return render(request,'relay station/add manage slot.html')


def relay_station_manage_slot_post(request):
    from_time = request.POST['from_time']
    to_time = request.POST['to_time']
    amount = request.POST['amount']

    ob = Slot_table()
    ob.fromtime = from_time
    ob.totime = to_time
    ob.date = datetime.today()
    ob.status = 'pending'
    ob.amount = amount
    ob.STATION=Station_table.objects.get(LOGIN_id=request.user.id)
    ob.save()
    return redirect('/myapp/view_slot_rs/')

def view_slot_rs(request):
    a=Slot_table.objects.filter(STATION__LOGIN_id=request.user.id)
    return render(request,'Relay station/Manage slot.html',{"data":a})


def UpdateStatusRelay(request,id):
    ob=Slot_table.objects.get(id=id)
    ob.status=request.POST['status']
    ob.save()
    return redirect("/myapp/view_slot_rs/")


def relay_manage_slot_post(request):
    from_time = request.POST['from_time']
    to_time = request.POST['to_time']
    amount = request.POST['amount']

    ob = Slot_table()
    ob.fromtime = from_time
    ob.totime = to_time
    ob.date = datetime.today()
    ob.status = 'available'
    ob.amount = amount
    ob.STATION=Station_table.objects.get(LOGIN_id=request.user.id)
    ob.save()
    return redirect('/myapp/view_slot_rs/')

def relay_edit_slot(request,id):
    from_time = request.POST['from_time']
    to_time = request.POST['to_time']
    amount = request.POST['amount']

    ob = Slot_table.objects.get(id=id)
    ob.fromtime = from_time
    ob.totime = to_time
    ob.date = datetime.today()
    ob.status = 'available'
    ob.amount = amount
    ob.STATION=Station_table.objects.get(LOGIN_id=request.user.id)
    ob.save()
    return redirect('/myapp/view_slot_rs/')

def relay_delete_slot(request,id):
    Slot_table.objects.get(id=id).delete()
    return redirect('/myapp/view_slot_rs/')


def relay_station_relay_station_home(request):
    return render(request,'relay station/relay station home.html')

def relay_station_send_notification(request):
    return render(request,'relay station/send notification.html')

def relay_station_send_reply(request):
    return render(request,'relay station/send reply.html')

def relay_station_verify_slot(request):
    a = Booking_table.objects.filter(SLOT__STATION__LOGIN__id=request.user.id)
    return render(request,'relay station/verify slot.html', {'data':a})


from myapp.blockchain.blockchain_helper import contract, w3

def RelayAcceptBooking(request, id):
    booking = Booking_table.objects.get(id=id)
    booking.status = "approved"
    booking.save()

    slot = booking.SLOT
    user = booking.USER

    tx = contract.functions.addBooking(
        booking.id,
        slot.id,
        user.id,
        slot.STATION.id,
        str(booking.date),
        str(booking.to_date),
        str(slot.fromtime),
        str(slot.totime),
        slot.amount,
        booking.status
    ).transact()

    w3.eth.wait_for_transaction_receipt(tx)

    return redirect('/myapp/relay_station_verify_slot/')






def RelayRejectBooking(request,id):
    ob=Booking_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    return redirect('/myapp/relay_station_verify_slot/')

def relay_station_view_complaint(request):
    a=Complaint_table_station.objects.filter(STATION__LOGIN__id=request.user.id)
    return render(request,'relay station/view complaint.html',{'data':a})


def reply_complaint_relay(request,id):
    if request.method == 'POST':
        reply=request.POST['reply']
        ob=Complaint_table_station.objects.get(id=id)
        ob.reply=reply
        ob.save()
        return redirect('/myapp/relay_station_view_complaint/')

def Relay_station_relay_home(request):
    return render(request,'Relay station/index.html')

def Relay_station_add_manage_slot(request):
    return render (request,'Relay station/add manage slot.html')

def relay_manage_service(request):
    if request.method == 'POST':
        name=request.POST['name']
        type=request.POST['type']
        photo=request.FILES['photo']
        timing=request.POST['time']
        description=request.POST['description']
        ob=relay_services()
        ob.STATION=Station_table.objects.get(LOGIN__id=request.user.id)
        ob.name=name
        ob.type=type
        ob.photo=photo
        ob.timing=timing
        ob.description=description
        ob.save()
        return redirect('/myapp/relay_manage_service/')
    ob=relay_services.objects.filter(STATION__LOGIN__id=request.user.id)
    return render(request,'Relay station/manage service.html',{'data':ob})

def relay_edit_service(request,id):
    ob=relay_services.objects.get(id=id)
    ob.name=request.POST['name']
    ob.type=request.POST['type']
    if 'photo' in request.FILES:
        ob.photo=request.FILES['photo']
    ob.timing=request.POST['time']
    ob.description=request.POST['description']
    ob.save()
    return redirect('/myapp/relay_manage_service/')

def relay_delete_service(request,id):
    relay_services.objects.get(id=id).delete()
    return redirect('/myapp/relay_manage_service/')



def delete_relay_station_manage_slot(request,id):
    ob=Slot_table.objects.get(id=id)
    ob.delete()
    return redirect("/myapp/view_slot_rs/")

def ManageNotifications(request):
    if request.method == 'POST':
        RelayNotifications(
            STATION=Station_table.objects.get(LOGIN__id=request.user.id),
            notification=request.POST['notification'],
            date=datetime.today(),
        ).save()
    ob=RelayNotifications.objects.filter(STATION__LOGIN__id=request.user.id)
    return render(request,'Relay station/manage notification.html',{'data':ob})

def DeleteNotification(request,id):
    RelayNotifications.objects.get(id=id).delete()
    return redirect("/myapp/ManageNotifications/")


from django.db.models import Sum
from datetime import datetime


def RelayBills(request):
    # Get start and end dates from the GET request (search form)
    start_date = request.GET.get('fdate')
    end_date = request.GET.get('tdate')

    # Base query: payments for bookings made at the current station
    # We follow the path: Booking_payment -> Booking_table -> Slot_table -> Station_table
    payments = Booking_payment.objects.filter(
        BOOKING__SLOT__STATION__LOGIN__id=request.user.id
    ).order_by('-date')

    # Apply date filters if they exist
    if start_date and end_date:
        payments = payments.filter(date__range=[start_date, end_date])
    elif start_date:
        payments = payments.filter(date__gte=start_date)
    elif end_date:
        payments = payments.filter(date__lte=end_date)

    # Calculate the total sum of the filtered payments
    total_revenue = payments.aggregate(Sum('amount'))['amount__sum'] or 0

    return render(request, 'Relay station/bills.html', {
        'data': payments,
        'total': total_revenue,
        'fdate': start_date,
        'tdate': end_date
    })

def station_change_password(request):
    return render(request,'station/change password.html')

def station_change_password_post(request):
    current_password = request.POST.get('current_password')
    new_password = request.POST.get('new_password')
    print(current_password)
    user = request.user
    if not user.check_password(current_password):
        print("qwertyui")
        messages.error(request,"current password is incorrect.")
        return redirect('/myapp/station_change_password/')
    user.set_password(new_password)
    user.save()
    update_session_auth_hash(request,user)
    messages.success(request,"password changed successfully.")
    return redirect('/myapp/login_get/')



def station_manage_repair_add_new(request):

    return render(request,'station/manage repair add new.html')

def station_manage_repair_add_new_post(request):
    name=request.POST['name']
    details=request.POST['details']
    type=request.POST['type']
    price=request.POST['price']

    ob = Service_table()
    ob.name = name
    ob.STATION = Station_table.objects.get(LOGIN__id=request.user.id)
    ob.details = details
    ob.type = type
    ob.price = price
    ob.save()
    return redirect("/myapp/station_manage_repair/")


def station_view_service_request(request):
    ob=Service_request_table.objects.filter(SERVICE__STATION__LOGIN__id=request.user.id)
    return render(request,'station/Verify service booking.html', {'data':ob})

def AcceptServiceRequest(reqquest,id):
    ob=Service_request_table.objects.get(id=id)
    ob.status='approved'
    ob.save()
    return redirect("/myapp/station_view_service_request/")

def RejectServiceRequest(reqquest,id):
    ob=Service_request_table.objects.get(id=id)
    ob.status='rejected'
    ob.save()
    return redirect("/myapp/station_view_service_request/")

def station_manage_repair(request):
    ob=Service_table.objects.filter(STATION__LOGIN__id=request.user.id)
    return render(request,'station/manage repair.html', {'data':ob})
def delete_station_manage_repair(request,id):
    ob=Service_table.objects.get(id=id)
    ob.delete()
    return redirect("/myapp/station_manage_repair/")

def station_manage_repair_edit(request,id):
    request.session['sid']=id
    ob=Service_table.objects.get(id=id)

    return render(request,'station/edit.html',{"data":ob})

def station_manage_repair_edit_post(request):
    name=request.POST['name']
    details=request.POST['details']
    type=request.POST['type']
    price=request.POST['price']

    ob = Service_table.objects.get(id=request.session['sid'])
    ob.name = name
    ob.STATION = Station_table.objects.get(LOGIN__id=request.user.id)
    ob.details = details
    ob.type = type
    ob.price = price
    ob.save()
    return redirect("/myapp/station_manage_repair/")


def station_manage_slot(request):
    ob=Slot_table.objects.filter(STATION__LOGIN__id=request.user.id)
    return render(request,'station/manage slot.html',{'data':ob})

def UpdateStatus(request,id):
    ob=Slot_table.objects.get(id=id)
    ob.status=request.POST['status']
    ob.save()
    return redirect("/myapp/station_manage_slot/")


def station_manage_slot_post(request):
    from_time = request.POST['from_time']
    to_time = request.POST['to_time']
    amount = request.POST['amount']

    ob = Slot_table()
    ob.fromtime = from_time
    ob.totime = to_time
    ob.date = datetime.today()
    ob.status = 'available'
    ob.amount = amount
    ob.STATION=Station_table.objects.get(LOGIN_id=request.user.id)
    ob.save()
    return redirect('/myapp/station_manage_slot/')

def station_edit_slot(request,id):
    from_time = request.POST['from_time']
    to_time = request.POST['to_time']
    amount = request.POST['amount']

    ob = Slot_table.objects.get(id=id)
    ob.fromtime = from_time
    ob.totime = to_time
    ob.date = datetime.today()
    ob.status = 'available'
    ob.amount = amount
    ob.STATION=Station_table.objects.get(LOGIN_id=request.user.id)
    ob.save()
    return redirect('/myapp/station_manage_slot/')

def station_delete_slot(request,id):
    Slot_table.objects.get(id=id).delete()
    return redirect('/myapp/station_manage_slot/')





# "=================================station''''''''''''''''''''''''''''''''''''''''''''''''''''''''''"



def station_station_home(request):
    return render(request,'station/index.html')
def station_verify_service_booking(request):
    a = Service_request_table.objects.all()
    return render(request,'station/verify service booking.html',{'data':a})

def station_verify_user_booking(request):
    ob=Booking_table.objects.filter(SLOT__STATION__LOGIN__id=request.user.id)
    return render(request,'station/verify user booking.html',{'data':ob})


def StationAcceptBooking(request, id):
    booking = Booking_table.objects.get(id=id)
    booking.status = "approved"
    booking.save()

    slot = booking.SLOT
    user = booking.USER

    tx = contract.functions.addBooking(
        booking.id,
        slot.id,
        user.id,
        slot.STATION.id,
        str(booking.date),
        str(booking.to_date),
        str(slot.fromtime),
        str(slot.totime),
        slot.amount,
        booking.status
    ).transact()

    w3.eth.wait_for_transaction_receipt(tx)

    return redirect('/myapp/station_verify_user_booking/')


def StationRejectBooking(request,id):
    ob=Booking_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    return redirect('/myapp/station_verify_user_booking/')


from django.db.models import Sum


from django.db.models import Sum
from django.shortcuts import render
# Ensure your models are imported here...

def station_view_bill(request):
    # Fixed relational path: Payment_service -> SERVICE_REQUEST -> SERVICE_NAME -> SERVICE (ServiceCenterTable) -> LOGIN
    service_bills = Payment_service.objects.filter(
        SERVICE_REQUEST__SERVICE_NAME__SERVICE__LOGIN__id=request.user.id
    )

    # Path for charging bills was correct
    charging_bills = Booking_payment.objects.filter(
        BOOKING__SLOT__STATION__LOGIN__id=request.user.id
    )

    # Calculate Totals
    total_service = service_bills.aggregate(Sum('amount'))['amount__sum'] or 0
    total_charging = charging_bills.aggregate(Sum('amount'))['amount__sum'] or 0
    total_combined = total_service + total_charging

    return render(
        request,
        'station/view bill.html',
        {
            'service': service_bills,
            'charging': charging_bills,
            'total_revenue': total_combined,
            'service_total': total_service,
            'charging_total': total_charging
        }
    )


def station_view_complaint(request):
    a = Complaint_table_station.objects.filter(STATION__LOGIN__id=request.user.id)
    return render(request,'station/view complaint.html',{'data':a})

def reply_complaint(request,id):
    if request.method == 'POST':
        reply=request.POST['reply']
        ob=Complaint_table_station.objects.get(id=id)
        ob.reply=reply
        ob.save()
        return redirect('/myapp/station_view_complaint/')


def station_view_profile(request):
    a = Station_table.objects.get(LOGIN__id=request.user.id)
    return render(request,'station/view profile.html',{'data':a})


def update_profile(request):
    a = Station_table.objects.get(LOGIN__id=request.user.id)
    return render(request,'station/update profile.html',{'data':a})



def update_profile_post(request):
    name=request.POST['name']
    phone=request.POST['phone']
    email=request.POST['email']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    place=request.POST['place']


    ob = Station_table.objects.get(LOGIN__id=request.user.id)
    ob.name = name
    ob.phone = phone
    ob.email = email
    ob.latitude = latitude
    ob.longitude = longitude
    ob.place = place
    if 'proof' in request.FILES:
        proof = request.FILES['proof']
        ob.proof = proof
    ob.save()

    return redirect("/myapp/station_view_profile/")



# =========


def user_registration(request):
    username=request.POST['username']
    password=request.POST['password']
    name=request.POST['name']
    place=request.POST['place']
    email=request.POST['email']
    photo=request.FILES['image']
    phone=request.POST['phone']
    user = User.objects.create(username=username, password=make_password(password),email=email,first_name=password)
    user.save()
    user.groups.add(Group.objects.get(name='user'))

    ob=User_table()

    ob.LOGIN = user
    ob.name = name
    ob.place = place
    ob.email = email
    ob.latitude = 0
    ob.longitude = 0
    ob.phone = phone
    ob.photo = photo
    ob.save()

    return  JsonResponse({"task":"ok"})

def and_login(request):
    username = request.POST['username']
    password = request.POST['password']
    user = authenticate(request,username = username , password = password)
    if user:
        print(user)
    if user is not None:
        if user.groups.filter(name="user").exists():
            login(request, user)
            return JsonResponse({"status": "ok", "lid": user.id})
        else:
            return JsonResponse({"status": "no"})
    else:
        return JsonResponse({"status": "no"})



def view_profile_flutter(request):
    lid=request.POST['lid']
    user = User_table.objects.get(LOGIN=lid)
    photo=request.build_absolute_uri(user.photo.url)if user.photo else""
    return JsonResponse({"name":user.name,"email": user.email,"phone": user.phone,"place": user.place,"photo": photo})

def update_profile_flutter(request):
    if request.method == "POST":
        lid = request.POST['lid']
        user = User_table.objects.get(LOGIN_id=lid)
        if 'photo' in request.FILES:
            user.photo=request.FILES['photo']
            user.save()
        user.name = request.POST['name']
        user.email = request.POST['email']
        user.phone = request.POST['phone']
        user.place = request.POST['place']
        user.save()
        return JsonResponse({"status": "ok"})


def UserSendFeedback(r):
    Feedback_table(
        rating=r.POST['rating'],
        feedback=r.POST['feedback'],
        USER=User_table.objects.get(LOGIN_id=r.POST['lid']),
        date=datetime.now()
    ).save()
    return JsonResponse({"status": "ok"})


def UserViewFeedbacks(r):
    ob=Feedback_table.objects.all()
    mdata=[]
    for i in ob:
        data={
            'user':i.USER.name,
            'user_photo':r.build_absolute_uri(i.USER.photo.url),
            'feedback':i.feedback,
            'rating':i.rating,
            'date':i.date,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok",'data':mdata})

def UserChangePassword(request):
    lid=request.POST['lid']
    current_password = request.POST['current_password']
    new_password = request.POST['new_password']
    user = User.objects.get(id=lid)
    f = check_password(current_password, user.password)
    if f:
        user = user
        user.set_password(new_password)
        user.save()
        return JsonResponse({'status': 'ok'})
    else:
        return JsonResponse({'status': 'fail'})


def UserAddVehicle(r):
    Vehicle_table(
        vehicle_name=r.POST['vehicle_name'],
        vehicle_no=r.POST['vehicle_no'],
        photo=r.FILES['photo'],
        vehicle_type=r.POST['vehicle_type'],
        USER=User_table.objects.get(LOGIN_id=r.POST['lid']),
    ).save()
    return JsonResponse({"status": "ok"})

def UserViewOwnVehicles(r):
    ob=Vehicle_table.objects.filter(USER__LOGIN_id=r.POST['lid'])
    mdata=[]
    for i in ob:
        data={
            'id':i.id,
            'vehicle_name':i.vehicle_name,
            'vehicle_no':i.vehicle_no,
            'photo':r.build_absolute_uri(i.photo.url),
            'vehicle_type':i.vehicle_type,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok",'data':mdata})

def UpdateVehicle(r):
    vid=r.POST['vid']
    ob=Vehicle_table.objects.get(id=vid)
    ob.vehicle_name=r.POST['vehicle_name']
    ob.vehicle_no=r.POST['vehicle_no']
    if 'photo' in r.FILES:
        ob.photo=r.FILES['photo']
    ob.vehicle_type=r.POST['vehicle_type']
    ob.save()
    return JsonResponse({"status": "ok"})

def RemoveVehicle(r):
    vid=r.POST['vid']
    Vehicle_table.objects.get(id=vid).delete()
    return JsonResponse({"status": "ok"})

def UserViewChargingStations(request):
    ob=Station_table.objects.all()
    services=relay_services.objects.all()
    sdata=[]
    for i in services:
        data={
            'id':i.id,
            'STATION_id':i.STATION.id,
            'name':i.name,
            'type':i.type,
            'photo':request.build_absolute_uri(i.photo.url),
            'timing':i.timing,
            'description':i.description,
        }
        sdata.append(data)
    mdata=[]
    for i in ob:
        data={
            'id':i.id,
            'name':i.name,
            'place':i.place,
            'email':i.email,
            'phone':i.phone,
            'latitude':str(i.latitude),
            'longitude':str(i.longitude),
            'proof':request.build_absolute_uri(i.proof.url),
            'type':i.type,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok",'data':mdata,'services':sdata})

def UserViewStationChargingSlots(r):
    sid=r.POST['sid']
    ob=Slot_table.objects.filter(STATION__id=sid,status='available')
    mdata = []
    for i in ob:
        data={
            'id':i.id,
            'from_time':i.fromtime,
            'to_time':i.totime,
            'amount':i.amount,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok",'data':mdata})

def UserBookChargingSlot(request):
    lid=request.POST['lid']
    sid=request.POST['sid']
    date=request.POST['date']
    Booking_table(
        SLOT_id=sid,
        USER=User_table.objects.get(LOGIN__id=lid),
        date=datetime.today(),
        to_date=date,
        status='pending'
    ).save()
    return JsonResponse({"status": "ok"})

def SendComplaintToStation(r):
    Complaint_table_station(
        USER=User_table.objects.get(LOGIN_id=r.POST['lid']),
        STATION_id=r.POST['sid'],
        complaint=r.POST['complaint'],
        date=datetime.today(),
        reply='pending'
    ).save()
    return JsonResponse({"status": "ok"})



def userviewservices(r):
    ob=ServiceCenterTable.objects.all()
    l=[]
    for i in ob:
        l.append({
            'id':i.id,
            'name':i.name,
            'place':i.place,
            'email':i.email,
            'type':i.type,
            'long':i.longitude,
            'lat':i.latitude,
            'photo': r.build_absolute_uri(i.photo.url)  ,
        })
    return JsonResponse({'status':'ok','data':l})


def UserViewmaintainanceServices(r):
    sid=r.POST['sid']
    ob=Service_table.objects.filter(SERVICE__id=sid)
    mdata = []
    for i in ob:
        data={
            'id':i.id,
            'type':i.type,
            'details':i.details,
            'price':i.price,
            'name':i.name,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok",'data':mdata})

def UserRequestServices(r):
    ob=Service_request_table()
    ob.date=datetime.today()
    ob.SERVICE_NAME_id=r.POST['service_id']
    ob.USER=User_table.objects.get(LOGIN__id=r.POST['lid'])
    ob.status='pending'
    ob.save()
    return JsonResponse({"status": "ok"})


def UserSendComplaint(r):
    App_complaint_table(
        complaint=r.POST['complaint'],
        reply='pending',
        date=datetime.today(),
        USER=User_table.objects.get(LOGIN_id=r.POST['lid']),
    ).save()
    return JsonResponse({"status": "ok"})

def ViewComplaintResponse(r):
    ob=App_complaint_table.objects.filter(USER__LOGIN__id=r.POST['lid'])
    mdata = []
    for i in ob:
        data={
            'complaint':i.complaint,
            'reply':i.reply,
            'date':i.date,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok",'data':mdata})

def UserViewParkings(r):
    ob=Parking_table.objects.filter(status='Accepted')
    mdata = []
    for i in ob:
        data = {
            'id': i.id,
            'name': i.name,
            'place': i.place,
            'email': i.email,
            'phone': i.phone,
            'latitude': str(i.latitude),
            'longitude': str(i.longitude),
            'proof': r.build_absolute_uri(i.idproof.url),
        }
        mdata.append(data)
    return JsonResponse({"status": "ok", 'data': mdata})

def ViewSlots(request):
    pid=request.POST['pid']
    ob=Parking_slot.objects.filter(status='available',PARKING__id=pid)
    mdata = []
    for i in ob:
        data = {
            'id':i.id,
            'from_time':i.fromtime,
            'to_time':i.totime,
            'slot_added_date':i.date,
            'amount':i.amount,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok", 'data': mdata})

def UserBookParkings(request):
    lid=request.POST['lid']
    sid=request.POST['sid']
    date=request.POST['date']
    Parking_slot_booking(
        PARKING_SLOT_id=sid,
        USER=User_table.objects.get(LOGIN__id=lid),
        date=datetime.today(),
        to_date=date,
        status='pending'
    ).save()
    return JsonResponse({"status": "ok"})

def ViewParkingBookingStatus(request):
    lid=request.POST['lid']
    ob=Parking_slot_booking.objects.filter(USER__LOGIN__id=lid)
    mdata = []
    for i in ob:
        data = {
            'id':i.id,
            'parking_name':i.PARKING_SLOT.PARKING.name,
            'parking_fromtime':i.PARKING_SLOT.fromtime,
            'parking_totime':i.PARKING_SLOT.totime,
            'booking_date':i.date,
            'booking_to':i.to_date,
            'status':i.status,
            'amount':i.PARKING_SLOT.amount,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok", 'data': mdata})




def raz_pay_parking(request):
    amount=request.POST['amount']
    sid=request.POST['sid']
    import razorpay
    razorpay_api_key = "rzp_test_MJOAVy77oMVaYv"
    razorpay_secret_key = "MvUZ03MPzLq3lkvMneYECQsk"

    razorpay_client = razorpay.Client(auth=(razorpay_api_key, razorpay_secret_key))

    # amount = 200
    amount= float(amount)*100

    # Create a Razorpay order (you need to implement this based on your logic)
    order_data = {
        'amount': amount,
        'currency': 'INR',
        'receipt': 'order_rcptid_11',
        'payment_capture': '1',  # Auto-capture payment
    }

    # Create an order
    order = razorpay_client.order.create(data=order_data)

    context = {
        'razorpay_api_key': razorpay_api_key,
        'amount': order_data['amount'],
        'currency': order_data['currency'],
        'order_id': order['id'],
    }

    obj = Parking_slot_booking.objects.get(id=sid)
    obj.status = 'paid'
    obj.save()

    return JsonResponse({"status": "ok",
                         'razorpay_api_key': razorpay_api_key,
                         'amount': order_data['amount'],
                         'currency': order_data['currency'],
                         'order_id': order['id'],
                         "id":sid})

def StationSlotStatusAndMaintainanceRequestStatus(request):
    lid=request.POST['lid']
    booking=Booking_table.objects.filter(USER__LOGIN__id=lid)
    maintenance=Service_request_table.objects.filter(USER__LOGIN__id=lid)
    bdata=[]
    mdata=[]
    for i in booking:
        data = {
            'id':i.id,
            'station':i.SLOT.STATION.name,
            'SLOT': i.SLOT.fromtime.strftime('%I:%M %p') + ' TO ' + i.SLOT.totime.strftime('%I:%M %p'),
            'booked_date':i.date,
            'booked_for_date':i.to_date,
            'amount':i.SLOT.amount,
            'status':i.status,
        }
        bdata.append(data)

    for i in maintenance:
        data = {
            'id':i.id,
            'station': i.SERVICE_NAME.SERVICE.name,
            'service_name': i.SERVICE_NAME.name,
            'service_price': i.SERVICE_NAME.price,
            'sid': i.SERVICE_NAME.id,
            'date': i.date,
            'status': i.status,
        }
        mdata.append(data)

    return JsonResponse({"status": "ok", 'charging': bdata,'maintenance': mdata})




def ViewStationComplaintResponse(request):
    lid=request.POST['lid']
    ob=Complaint_table_station.objects.filter(USER__LOGIN__id=lid)
    mdata = []
    for i in ob:
        data = {
            'id':i.id,
            'station':i.STATION.name,
            'complaint':i.complaint,
            'reply':i.reply,
            'date':i.date,
        }
        mdata.append(data)
    return JsonResponse({"status": "ok", 'charging': mdata})


def raz_pay_charging_slot(request):
    amount=request.POST['amount']
    sid=request.POST['sid']
    import razorpay
    razorpay_api_key = "rzp_test_MJOAVy77oMVaYv"
    razorpay_secret_key = "MvUZ03MPzLq3lkvMneYECQsk"

    razorpay_client = razorpay.Client(auth=(razorpay_api_key, razorpay_secret_key))

    # amount = 200
    amount= float(amount)*100

    # Create a Razorpay order (you need to implement this based on your logic)
    order_data = {
        'amount': amount,
        'currency': 'INR',
        'receipt': 'order_rcptid_11',
        'payment_capture': '1',  # Auto-capture payment
    }

    # Create an order
    order = razorpay_client.order.create(data=order_data)

    context = {
        'razorpay_api_key': razorpay_api_key,
        'amount': order_data['amount'],
        'currency': order_data['currency'],
        'order_id': order['id'],
    }

    obj = Booking_table.objects.get(id=sid)
    obj.status = 'paid'
    obj.save()
    ob=Booking_payment()
    ob.BOOKING_id=sid
    ob.date=datetime.today()
    ob.status='paid'
    ob.amount=request.POST['amount']
    ob.save()

    return JsonResponse({"status": "ok",
                         'razorpay_api_key': razorpay_api_key,
                         'amount': order_data['amount'],
                         'currency': order_data['currency'],
                         'order_id': order['id'],
                         "id":sid})


def raz_pay_maintenance(request):
    amount=request.POST['amount']
    sid=request.POST['sid']
    import razorpay
    razorpay_api_key = "rzp_test_MJOAVy77oMVaYv"
    razorpay_secret_key = "MvUZ03MPzLq3lkvMneYECQsk"

    razorpay_client = razorpay.Client(auth=(razorpay_api_key, razorpay_secret_key))

    # amount = 200
    amount= float(amount)*100

    # Create a Razorpay order (you need to implement this based on your logic)
    order_data = {
        'amount': amount,
        'currency': 'INR',
        'receipt': 'order_rcptid_11',
        'payment_capture': '1',  # Auto-capture payment
    }

    # Create an order
    order = razorpay_client.order.create(data=order_data)

    context = {
        'razorpay_api_key': razorpay_api_key,
        'amount': order_data['amount'],
        'currency': order_data['currency'],
        'order_id': order['id'],
    }

    obj = Service_request_table.objects.get(id=sid)
    obj.status = 'paid'
    obj.save()
    ob=Payment_service()
    ob.SERVICE_REQUEST_id=sid
    ob.date=datetime.today()
    ob.status='paid'
    ob.amount=request.POST['amount']
    ob.save()

    return JsonResponse({"status": "ok",
                         'razorpay_api_key': razorpay_api_key,
                         'amount': order_data['amount'],
                         'currency': order_data['currency'],
                         'order_id': order['id'],
                         "id":sid})




def UserViewFullBillDetails(request):
    lid = request.POST['lid']

    charging_data = []
    parking_data = []
    maintenance_data = []

    # ================= CHARGING BILLS (PAID) =================
    charging_payments = Booking_payment.objects.filter(
        BOOKING__USER__LOGIN__id=lid,
        status='paid'
    )

    for p in charging_payments:
        b = p.BOOKING
        slot = b.SLOT

        charging_data.append({
            'id': p.id,
            'station': slot.STATION.name,
            'slot_time': slot.fromtime.strftime('%I:%M %p') +
                         ' TO ' +
                         slot.totime.strftime('%I:%M %p'),
            'slot_date': slot.date,
            'from_date': b.date,
            'to_date': b.to_date,
            'amount': p.amount,
            'status': 'paid',
        })

    # ================= PARKING BILLS (PAID) =================
    parking_bookings = Parking_slot_booking.objects.filter(
        USER__LOGIN__id=lid,
        status='paid'
    )

    for p in parking_bookings:
        slot = p.PARKING_SLOT

        parking_data.append({
            'id': p.id,
            'station': slot.PARKING.name,
            'slot_time': slot.fromtime.strftime('%I:%M %p') +
                         ' TO ' +
                         slot.totime.strftime('%I:%M %p'),
            'slot_date': slot.date,
            'from_date': p.date,
            'to_date': p.to_date,
            'amount': slot.amount,
            'status': 'paid',
        })

    # ================= MAINTENANCE BILLS (PAID) =================
    service_payments = Payment_service.objects.filter(
        SERVICE_REQUEST__USER__LOGIN__id=lid,
        status='paid'
    )

    for sp in service_payments:
        sr = sp.SERVICE_REQUEST
        service = sr.SERVICE

        maintenance_data.append({
            'id': sp.id,
            'station': service.STATION.name,
            'service_name': service.name,
            'service_type': service.type,
            'details': service.details,
            'date': sp.date,
            'amount': sp.amount,
            'status': 'paid',
        })

    return JsonResponse({
        "status": "ok",
        "charging": charging_data,
        "parking": parking_data,
        "maintenance": maintenance_data
    })

def ViewNotification(request):
    ob=RelayNotifications.objects.all()
    mdata=[]
    for i in ob:
        data={
            'station': i.STATION.id,
            'notification': i.notification,
            'date': i.date,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})

def ServiceHome(request):
    return render(request, 'service/service_home.html')


def servicecenter_manage_repair(request):
    ob = Service_table.objects.filter(SERVICE__LOGIN__id=request.user.id)
    return render(request, 'service/manage repair.html', {'data': ob})


def servicecenter_manage_repair_add_new(request):
    return render(request, 'service/manage repair add new.html')


def servicecenter_manage_repair_add_new_post(request):
    ob = Service_table()
    ob.name = request.POST['name']
    ob.SERVICE = ServiceCenterTable.objects.get(LOGIN__id=request.user.id)
    ob.details = request.POST['details']
    ob.type = request.POST['type']
    ob.price = request.POST['price']
    ob.save()
    return redirect('/myapp/servicecenter_manage_repair/')


def delete_servicecenter_manage_repair(request, id):
    Service_table.objects.get(id=id, SERVICE__LOGIN__id=request.user.id).delete()
    return redirect('/myapp/servicecenter_manage_repair/')


def servicecenter_manage_repair_edit(request, id):
    request.session['service_edit_id'] = id
    ob = Service_table.objects.get(id=id, SERVICE__LOGIN__id=request.user.id)
    return render(request, 'service/edit.html', {'data': ob})


def servicecenter_manage_repair_edit_post(request):
    ob = Service_table.objects.get(
        id=request.session['service_edit_id'],
        SERVICE__LOGIN__id=request.user.id
    )
    ob.name = request.POST['name']
    ob.SERVICE = ServiceCenterTable.objects.get(LOGIN__id=request.user.id)
    ob.details = request.POST['details']
    ob.type = request.POST['type']
    ob.price = request.POST['price']
    ob.save()
    return redirect('/myapp/servicecenter_manage_repair/')


def servicecenter_view_service_request(request, service_id=None):
    service_filter = Service_table.objects.filter(SERVICE__LOGIN__id=request.user.id)
    current_service = None

    if service_id is not None:
        current_service = service_filter.get(id=service_id)
        ob = Service_request_table.objects.filter(
            SERVICE_NAME__id=service_id,
            SERVICE_NAME__SERVICE__LOGIN__id=request.user.id
        ).order_by('-date')
    else:
        ob = Service_request_table.objects.filter(
            SERVICE_NAME__SERVICE__LOGIN__id=request.user.id
        ).order_by('-date')

    return render(
        request,
        'service/view requests.html',
        {
            'data': ob,
            'services': service_filter.order_by('name'),
            'current_service': current_service,
        }
    )


def servicecenter_view_feedback(request, service_id=None):
    services = Service_table.objects.filter(
        SERVICE__LOGIN__id=request.user.id
    ).order_by('name')
    current_service = None
    all_feedback = service_feedbacks.objects.filter(
        SERVICE__SERVICE__LOGIN__id=request.user.id
    ).select_related('SERVICE', 'USER')
    feedback_filter = all_feedback

    if service_id is not None:
        current_service = services.get(id=service_id)
        feedback_filter = feedback_filter.filter(SERVICE_id=service_id)

    feedback_entries = feedback_filter.order_by('-date', '-id')
    service_summaries = services.annotate(
        feedback_count=Count('service_feedbacks'),
        average_rating=Avg('service_feedbacks__rating'),
    )

    return render(
        request,
        'service/view feedback.html',
        {
            'data': feedback_entries,
            'services': service_summaries,
            'current_service': current_service,
            'total_feedbacks': feedback_entries.count(),
            'overall_feedbacks': all_feedback.count(),
            'average_rating': feedback_entries.aggregate(avg=Avg('rating'))['avg'],
        }
    )


def servicecenter_reply_feedback(request, feedback_id):
    feedback = service_feedbacks.objects.get(
        id=feedback_id,
        SERVICE__SERVICE__LOGIN__id=request.user.id
    )
    if not feedback.reply:
        reply_text = request.POST.get('reply', '').strip()
        if reply_text:
            feedback.reply = reply_text
            feedback.save()

    service_id = request.POST.get('service_id')
    if service_id:
        return redirect(f"/myapp/servicecenter_view_feedback/{service_id}/")
    return redirect('/myapp/servicecenter_view_feedback/')


def AcceptServiceCenterRequest(request, id):
    ob = Service_request_table.objects.get(id=id, SERVICE_NAME__SERVICE__LOGIN__id=request.user.id)
    ob.status = 'approved'
    ob.save()
    return redirect(f"/myapp/servicecenter_view_service_request/{ob.SERVICE_NAME.id}/")


def RejectServiceCenterRequest(request, id):
    ob = Service_request_table.objects.get(id=id, SERVICE_NAME__SERVICE__LOGIN__id=request.user.id)
    ob.status = 'rejected'
    ob.save()
    return redirect(f"/myapp/servicecenter_view_service_request/{ob.SERVICE_NAME.id}/")


def userservicefeedback(request,lid,sid):
    try:
        if request.method == 'POST':
            user=User_table.objects.get(LOGIN_id=lid)
            service_feedbacks.objects.create(SERVICE_id=sid,USER=user,feedbacks=request.POST.get('feedback'),rating=request.POST.get('rating'))
            return JsonResponse({'status':'ok'})
        if request.method == 'GET':
            a=service_feedbacks.objects.filter(USER__LOGIN_id=lid,SERVICE_id=sid).values()
            l=list(a)
            return JsonResponse({'status':'ok','data':l})
        return JsonResponse({'status':'invalid'})
    except Exception as e:
        print(e)
        return JsonResponse({'status':str(e)})

def userViewservicefeedback(request):
    sid=request.POST['sid']
    a=service_feedbacks.objects.filter(SERVICE_id=sid).values()
    return JsonResponse({'status':'ok','data':list(a)})
    

    

