"""
URL configuration for secure_volt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [

    path('login_get/', views.login_get),
    path('admin_new/', views.admin_new),
    path('login_post/', views.login_post),


    path('admin_add_station/',views.admin_add_station),
    path('admin_edit_station/<id>/',views.admin_edit_station),
    path('delete_station/<id>/',views.delete_station),
    path('add_station_post/',views.add_station_post),
    path('edit_station_post/',views.edit_station_post),
    path('admin_change_password/',views.admin_change_password),
    path('change_password_post/',views.change_password_post),
    path('admin_managestation/',views.admin_managestation),
    path('admin_send_reply/',views.admin_send_reply),
    path('admin_verify_parking/',views.admin_verify_parking),
    path('AcceptParking/<id>/',views.AcceptParking),
    path('RejectParking/<id>/',views.RejectParking),
    path('accept_parking_booking/<id>/',views.accept_parking_booking),
    path('reject_parking_booking/<id>/',views.reject_parking_booking),
    path('ReplyComplaint/<id>/',views.ReplyComplaint),
    path('admin_view_book/', views.admin_view_book),
    path('admin_view_complaint/', views.admin_view_complaint),
    path('admin_view_feedback/', views.admin_view_feedback),
    path('admin_view_user/', views.admin_view_user),
    path('admin_home/', views.admin_home),
    path('ManageServices/', views.ManageServices),
    path('EditServiceCenter/<id>/', views.EditServiceCenter),
    path('RemoveServiceCenter/<id>/', views.RemoveServiceCenter),

    path('parking_add_parking_slot/',views.parking_add_parking_slot),
    path('add_parking_post/',views.add_parking_post),
    path('parking_manage_parking_slot/',views.parking_manage_parking_slot),
    path('parking_register/',views.parking_register),
    path('parking_register_post/',views.parking_register_post),
    path('parking_verify_booking/',views.parking_verify_booking),
    path('parking_home/',views.parking_home),
    path('update_status/<id>',views.update_status),
    path('delete_parking_manage_parking_slot/<id>',views.delete_parking_manage_parking_slot),
    path('update_status_post/',views.update_status_post),
    path('view_slot_rs/',views.view_slot_rs),
    path('UpdateStatusRelay/<id>/',views.UpdateStatusRelay),
    path('relay_edit_slot/<id>/',views.relay_edit_slot),
    path('relay_delete_slot/<id>/',views.relay_delete_slot),
    path('RelayAcceptBooking/<id>/',views.RelayAcceptBooking),
    path('RelayRejectBooking/<id>/',views.RelayRejectBooking),
    path('reply_complaint_relay/<id>/',views.reply_complaint_relay),
    path('relay_manage_slot_post/',views.relay_manage_slot_post),
    path('relay_change_password_post/',views.relay_change_password_post),
    path('ManageNotifications/',views.ManageNotifications),
    path('RelayBills/',views.RelayBills),
    path('DeleteNotification/<id>/',views.DeleteNotification),

    path('relay_station_change_password/',views.relay_station_change_password),
    path('relay_station_manage_slot/',views.relay_station_manage_slot),
    path('relay_station_relay_station_home/',views.relay_station_relay_station_home),
    path('relay_station_send_notification/',views.relay_station_send_notification),
    path('relay_station_send_reply/',views.relay_station_send_reply),
    path('relay_station_verify_slot/',views.relay_station_verify_slot),
    path('relay_station_view_complaint/',views.relay_station_view_complaint),
    path('Relay_station_relay_home/', views.Relay_station_relay_home),
    path('Relay_station_add_manage_slot/', views.Relay_station_add_manage_slot),
    path('relay_station_manage_slot_post/',views.relay_station_manage_slot_post),
    path('delete_relay_station_manage_slot/<id>',views.delete_relay_station_manage_slot),
    path('UpdateStatus/<id>/',views.UpdateStatus),
    path('relay_manage_service/',views.relay_manage_service),
    path('relay_edit_service/<id>',views.relay_edit_service),
    path('relay_delete_service/<id>',views.relay_delete_service),



    path('station_change_password/', views.station_change_password),
    path('station_change_password_post/', views.station_change_password_post),

    path('station_manage_repair_add_new/', views.station_manage_repair_add_new),
    path('station_manage_repair_add_new_post/',views.station_manage_repair_add_new_post),

    path('station_manage_repair/', views.station_manage_repair),
    path('delete_station_manage_repair/<id>/',views.delete_station_manage_repair),
    path('station_manage_repair_edit/<id>/',views.station_manage_repair_edit),
    path('station_view_service_request/', views.station_view_service_request),
    path('AcceptServiceRequest/<id>/', views.AcceptServiceRequest),
    path('RejectServiceRequest/<id>/', views.RejectServiceRequest),
    path('station_manage_repair_edit_post/', views.station_manage_repair_edit_post),
    path('station_manage_slot/', views.station_manage_slot),
    path('station_manage_slot_post/', views.station_manage_slot_post),
    path('station_edit_slot/<id>/', views.station_edit_slot),
    path('station_delete_slot/<id>/', views.station_delete_slot),
    path('station_station_home/', views.station_station_home),
    path('station_verify_service_booking/', views.station_verify_service_booking),
    path('station_verify_user_booking/', views.station_verify_user_booking),
    path('StationAcceptBooking/<id>/', views.StationAcceptBooking),
    path('StationRejectBooking/<id>/', views.StationRejectBooking),
    path('reply_complaint/<id>/', views.reply_complaint),
    path('station_view_bill/', views.station_view_bill),
    path('station_view_complaint/', views.station_view_complaint),
    path('station_view_profile/', views.station_view_profile),
    path('update_profile/', views.update_profile),
    path('update_profile_post/', views.update_profile_post),

    # -================ Flutter
    path('and_login/', views.and_login),
    path('user_registration/', views.user_registration),
    path('view_profile_flutter/', views.view_profile_flutter),
    path('update_profile_flutter/', views.update_profile_flutter),
    path('UserViewFeedbacks/', views.UserViewFeedbacks),
    path('UserSendFeedback/', views.UserSendFeedback),
    path('UserChangePassword/', views.UserChangePassword),
    path('UserAddVehicle/', views.UserAddVehicle),
    path('UserViewOwnVehicles/', views.UserViewOwnVehicles),
    path('UpdateVehicle/', views.UpdateVehicle),
    path('RemoveVehicle/', views.RemoveVehicle),
    path('UserViewChargingStations/', views.UserViewChargingStations),
    path('UserSendComplaint/', views.UserSendComplaint),
    path('ViewComplaintResponse/', views.ViewComplaintResponse),
    path('UserViewParkings/', views.UserViewParkings),
    path('ViewSlots/', views.ViewSlots),
    path('UserBookParkings/', views.UserBookParkings),
    path('ViewParkingBookingStatus/', views.ViewParkingBookingStatus),
    path('raz_pay_parking/', views.raz_pay_parking),
    path('raz_pay_charging_slot/', views.raz_pay_charging_slot),
    path('raz_pay_maintenance/', views.raz_pay_maintenance),
    path('SendComplaintToStation/', views.SendComplaintToStation),
    path('UserViewStationChargingSlots/', views.UserViewStationChargingSlots),
    path('UserBookChargingSlot/', views.UserBookChargingSlot),
    path('UserViewmaintainanceServices/', views.UserViewmaintainanceServices),
    path('UserRequestServices/', views.UserRequestServices),
    path('StationSlotStatusAndMaintainanceRequestStatus/', views.StationSlotStatusAndMaintainanceRequestStatus),
    path('ViewStationComplaintResponse/', views.ViewStationComplaintResponse),
    path('UserViewFullBillDetails/', views.UserViewFullBillDetails),
    path('ViewNotification/', views.ViewNotification),
    path('userviewservices/', views.userviewservices),
    path('userViewservicefeedback/', views.userViewservicefeedback),
    path('userservicefeedback/<lid>/<sid>/', views.userservicefeedback),

    ############Service
    path('ServiceHome/', views.ServiceHome),
    path('servicecenter_manage_repair/', views.servicecenter_manage_repair),
    path('servicecenter_manage_repair_add_new/', views.servicecenter_manage_repair_add_new),
    path('servicecenter_manage_repair_add_new_post/', views.servicecenter_manage_repair_add_new_post),
    path('delete_servicecenter_manage_repair/<id>/', views.delete_servicecenter_manage_repair),
    path('servicecenter_manage_repair_edit/<id>/', views.servicecenter_manage_repair_edit),
    path('servicecenter_manage_repair_edit_post/', views.servicecenter_manage_repair_edit_post),
    path('servicecenter_view_service_request/', views.servicecenter_view_service_request),
    path('servicecenter_view_service_request/<service_id>/', views.servicecenter_view_service_request),
    path('servicecenter_view_feedback/', views.servicecenter_view_feedback),
    path('servicecenter_view_feedback/<service_id>/', views.servicecenter_view_feedback),
    path('servicecenter_reply_feedback/<feedback_id>/', views.servicecenter_reply_feedback),
    path('AcceptServiceCenterRequest/<id>/', views.AcceptServiceCenterRequest),
    path('RejectServiceCenterRequest/<id>/', views.RejectServiceCenterRequest),

]
