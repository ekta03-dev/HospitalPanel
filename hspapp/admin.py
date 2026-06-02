from django.contrib import admin
from hspapp.models import (Hospital, Staff, Patient, Room, RoomBedMapper, Appointment, AppointmentTimeline, PatientTimeline)
# Register your models here.


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ['id', 'hsp_object_id', 'hsp_name', 'hsp_hid', 'hsp_address', 'hsp_city', 'hsp_pincode', 'hsp_state', 'hsp_mobile', 'is_active']
    search_fields = ['hsp_name']

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'dr_code', 'other_code', 'age', 'address', 'dob', 'role', 'is_active']
    search_fields = ['user']

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'patient_id', 'email', 'mobile', 'age', 'gender',
                    'address', 'blood_group', 'date_of_addmission', 'date_of_discharge', 'total_treatment_fees',
                    'advance_fees', 'remaining_fees', 'room_bed', 'admission_type', 'is_discharged']
    search_fields = ['first_name']

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['id', 'room_no', 'bed_capacity', 'is_occupied', 'is_active']
    search_fields = ['room_no']

@admin.register(RoomBedMapper)
class RoomBedMapperAdmin(admin.ModelAdmin):
    list_display = ['id', 'room', 'bed', 'is_active']
    search_fields = ['room']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'mobile', 'age', 'gender', 'date', 'timing']
    search_fields = ['first_name']

@admin.register(AppointmentTimeline)
class AppointmentTimelineAdmin(admin.ModelAdmin):
    list_display = ['id', 'appointment', 'action_by', 'action']
    search_fields = ['appointment']

@admin.register(PatientTimeline)
class PatientTimelineAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'action_by', 'action']
    search_fields = ['patient']