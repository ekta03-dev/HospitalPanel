from django.db import models
from util.model_mixin import BasicTimeStamp
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator
from appone.models import (Disease, Treatment, Medicine, Bed, Specialization, Degree, Role)
from userapp.models import (User,)
from util.choices import (GenderChoices, BloodGroupChoices, AdmissionTypeChoices)
from datetime import time

# Create your models here.
class Hospital(BasicTimeStamp):
    hsp_object_id =  models.CharField(null=True, blank=True, max_length=50)
    hsp_name = models.CharField(null=True, blank=True, max_length=255)
    hsp_hid = models.CharField(unique=True, max_length=15, null=True, blank=True)
    hsp_address=models.TextField(null=True, blank=True)
    hsp_city=models.CharField(max_length=50, blank=True, null=True)
    hsp_pincode = models.IntegerField(validators=[RegexValidator(regex="^\d{6}$")], null=True, blank=True)
    hsp_state = models.CharField(max_length=100, blank=True, null=True)
    hsp_mobile = models.CharField(unique=False, null=True, max_length=15, validators=[RegexValidator(regex="^\d{10}$")], blank=True)
    is_active = models.BooleanField(default=True)
    working_hr = models.IntegerField(null=True, blank=True)
    
    class Meta:
        verbose_name = _('Hospital')
        verbose_name_plural = _('Hospitals')

    def __str__(self):
        return f"{self.hsp_hid} | {self.hsp_name}"
    
class Staff(BasicTimeStamp):
    user = models.ForeignKey(User, related_name='staff_user', on_delete=models.CASCADE, null=True, blank=True)
    role = models.ForeignKey(Role, related_name='staff_role', on_delete=models.CASCADE, null=True, blank=True)
    dr_code = models.CharField(null=True, blank=True, max_length=50)
    other_code = models.CharField(null=True, blank=True, max_length=50)
    age = models.IntegerField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    degree = models.ManyToManyField(Degree, related_name='staff_degree')
    specialization = models.ManyToManyField(Specialization, related_name='staff_specialization')
    rank = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Staff')
        verbose_name_plural = _('Staff')

    def __str__(self):
        return f"{self.user} | {self.dr_code}"

class Room(BasicTimeStamp):
    room_no = models.CharField(null=True, blank=True, max_length=255)
    bed_capacity = models.IntegerField(null=True, blank=True)
    is_occupied = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Room')
        verbose_name_plural = _('Rooms')

    def __str__(self):
        return f"{self.room_no} | {self.bed_capacity}"
    
class RoomBedMapper(BasicTimeStamp):
    room = models.ForeignKey(Room, related_name='room_bed_mapper_room', on_delete=models.CASCADE, null=True, blank=True)
    bed = models.ForeignKey(Bed, related_name='room_bed_mapper_bed', on_delete=models.CASCADE, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('RoomBedMapper')
        verbose_name_plural = _('RoomBedMappers')

    def __str__(self):
        return f"{self.room} | {self.bed}"
      
class Patient(BasicTimeStamp):
    first_name = models.CharField(null=True, blank=True, max_length=255)
    last_name = models.CharField(null=True, blank=True, max_length=255)
    patient_id = models.CharField(null=True, blank=True, max_length=50)
    email = models.EmailField(null=True, blank=True)
    mobile = models.CharField(unique=False, null=True, max_length=15, validators=[RegexValidator(regex="^\d{10}$")], blank=True)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=20, choices=GenderChoices, default=GenderChoices.MALE, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    blood_group = models.CharField(max_length=20, choices=BloodGroupChoices, default=BloodGroupChoices.A_POSITIVE, null=True, blank=True)
    disease = models.ManyToManyField(Disease, related_name='patient_disease')
    treatment = models.ManyToManyField(Treatment, related_name='patient_treatment')
    date_of_addmission = models.DateField(null=True, blank=True)
    date_of_discharge = models.DateField(null=True, blank=True)
    total_treatment_fees = models.IntegerField(null=True, blank=True)
    advance_fees = models.IntegerField(null=True, blank=True)
    remaining_fees = models.IntegerField(null=True, blank=True)
    medicine = models.ManyToManyField(Medicine, related_name='patient_medicine')
    doctor = models.ManyToManyField(Staff, related_name='patient_doctor')
    nurse = models.ManyToManyField(Staff, related_name='patient_nurse')
    room_bed = models.ForeignKey(RoomBedMapper, related_name='patient_room_bed', on_delete=models.CASCADE, null=True, blank=True)
    admission_type = models.CharField(max_length=50, choices=AdmissionTypeChoices, default=AdmissionTypeChoices.SCHEDULED, null=True, blank=True)
    is_discharged = models.BooleanField(default=False)

    class Meta:
        verbose_name = _('Patient')
        verbose_name_plural = _('Patients')

    def __str__(self):
        return f"{self.first_name} | {self.last_name}"
    
    def get_full_name(self):
        return f'{self.first_name if self.first_name else ""} {self.last_name if self.last_name else ""}'
    
class Appointment(BasicTimeStamp):
    first_name = models.CharField(null=True, blank=True, max_length=255)
    last_name = models.CharField(null=True, blank=True, max_length=255)
    mobile = models.CharField(unique=False, null=True, max_length=15, validators=[RegexValidator(regex="^\d{10}$")], blank=True)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=20, choices=GenderChoices, default=GenderChoices.MALE, null=True, blank=True)
    doctor = models.ManyToManyField(Staff, related_name='appointment_doctor')
    date = models.DateField(null=True, blank=True)
    timing = models.TimeField(null=True, blank=True)

    class Meta:
        verbose_name = _('Appointment')
        verbose_name_plural = _('Appointments')

    def __str__(self):
        return f"{self.first_name} | {self.last_name}"

class AppointmentTimeline(BasicTimeStamp):
    appointment = models.ForeignKey(Appointment, related_name='appointment_timeline', on_delete=models.CASCADE, null=True, blank=True)
    action_by = models.ForeignKey(User, related_name='action_by_timeline_appoint', on_delete=models.CASCADE, null=True, blank=True)
    action = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name = _('AppointmentTimeline')
        verbose_name_plural = _('AppointmentTimelines')

    def __str__(self):
        return f"{self.appointment} | {self.action_by}"

class PatientTimeline(BasicTimeStamp):
    patient = models.ForeignKey(Patient, related_name='patient_timeline', on_delete=models.CASCADE, null=True, blank=True)
    action_by = models.ForeignKey(User, related_name='action_by_timeline', on_delete=models.CASCADE, null=True, blank=True)
    action = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name = _('PatientTimeline')
        verbose_name_plural = _('PatientTimelines')

    def __str__(self):
        return f"{self.patient} | {self.action_by}"
    
class StaffRoster(BasicTimeStamp):
    staff = models.ForeignKey(Staff, related_name='staff_roster', null=True, blank=True, on_delete=models.CASCADE)
    date = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Staff Roster')
        verbose_name_plural = _('Staff Rosters')

    def __str__(self):
        return f"{self.staff} | {self.date}"