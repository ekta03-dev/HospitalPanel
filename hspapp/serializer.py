from random import random

from hspapp.models import (Patient, Staff, PatientTimeline, AppointmentTimeline, Appointment, Hospital)
from rest_framework import serializers
from appone.models import (Disease, Treatment, Medicine)
from datetime import datetime

class FillPatientFormSerializer(serializers.ModelSerializer):
    disease = serializers.PrimaryKeyRelatedField(queryset=Disease.objects.all(), many=True)
    treatment = serializers.PrimaryKeyRelatedField(queryset=Treatment.objects.all(), many=True)
    medicine = serializers.PrimaryKeyRelatedField(queryset=Medicine.objects.all(), many=True)
    doctor = serializers.PrimaryKeyRelatedField(queryset=Staff.objects.filter(role__name='doctor'), many=True)
    nurse = serializers.PrimaryKeyRelatedField(queryset=Staff.objects.filter(role__name='nurse'), many=True)

    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'patient_id', 'email', 'mobile', 'age', 'gender',
                  'address', 'blood_group', 'disease', 'treatment', 'date_of_addmission',
                  'date_of_discharge', 'total_treatment_fees', 'advance_fees', 'remaining_fees',
                  'medicine', 'doctor', 'nurse', 'room_bed', 'admission_type', 'is_discharged']
        
    def create(self, validated_data):
        diseases = validated_data.pop('disease', [])
        treatment = validated_data.pop('treatment', [])
        medicine = validated_data.pop('medicine', [])
        doctor = validated_data.pop('doctor', [])
        nurse = validated_data.pop('nurse', [])
        patient_id = random.randint(100000, 999999)
        patient_id = f"PID{patient_id}"
        validated_data['patient_id'] = patient_id
        patient = Patient.objects.create(**validated_data)
        patient.disease.add(*diseases)
        patient.treatment.add(*treatment)
        patient.medicine.add(*medicine)
        patient.doctor.add(*doctor)
        patient.nurse.add(*nurse)
        return patient

class DiseaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disease
        fields = ['id', 'name']

class TreatmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['id', 'name']

class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = ['id', 'name']

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['id']

    def to_representation(self, instance):
        data = super(DoctorSerializer, self).to_representation(instance)
        data['dr_name'] = instance.user.get_full_name()
        return data

class NurseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['id']

    def to_representation(self, instance):
        data = super(NurseSerializer, self).to_representation(instance)
        data['nurse_name'] = instance.user.get_full_name()
        return data

class GetPatientDetailsSerializer(serializers.ModelSerializer):
    pid = serializers.IntegerField(source='id', read_only=True)
    disease = DiseaseSerializer(many=True, read_only=True)
    treatment = TreatmentSerializer(many=True, read_only=True)
    medicine = MedicineSerializer(many=True, read_only=True)
    doctor = DoctorSerializer(many=True, read_only=True)
    nurse = NurseSerializer(many=True, read_only=True)

    class Meta:
        model = Patient
        fields = ['pid', 'first_name', 'last_name', 'patient_id', 'email', 'mobile', 'age', 'gender', 
                  'address', 'blood_group', 'disease', 'treatment', 'date_of_addmission', 
                  'date_of_discharge', 'total_treatment_fees', 'advance_fees', 'remaining_fees', 
                  'medicine', 'doctor', 'nurse', 'room_bed', 'admission_type', 'is_discharged']

class DisplayPatientDetailsSerializer(serializers.ModelSerializer):
    pid = serializers.IntegerField(source='id', read_only=True)
    disease_name = serializers.SerializerMethodField()
    class Meta:
        model = Patient
        fields = ['pid', 'first_name', 'last_name', 'patient_id', 'email', 'mobile', 'age', 'gender', 
                  'address', 'blood_group', 'disease', 'disease_name', 'treatment', 'date_of_addmission', 
                  'date_of_discharge', 'total_treatment_fees', 'advance_fees', 'remaining_fees', 
                  'medicine', 'doctor', 'nurse', 'room_bed', 'admission_type', 'is_discharged']
        
    def get_disease_name(self, obj):
        
        return [dis.name for dis in obj.disease.all()]

class EditPatientDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'email', 'mobile', 'age',
                  'address', 'blood_group', 'disease', 'treatment', 'date_of_addmission', 
                  'date_of_discharge', 'total_treatment_fees', 'advance_fees', 'remaining_fees', 
                  'medicine', 'doctor', 'nurse', 'room_bed', 'admission_type', 'is_discharged']
        
    def update(self, instance, validated_data):
        user = self.context.get('user')
        instance = super().update(instance, validated_data)
        timeline_patient = {
            "patient" : instance.pk,
            "action" : "Patient form updated successfully",
            "action_by" : user.pk if user else None
        }
        s1 = PatientTimelineSerializer(data=timeline_patient)
        if s1.is_valid():
            s1.save()
        return instance
    
class AllPatientDetailsSerializer(serializers.ModelSerializer):
    pid = serializers.IntegerField(source='id', read_only=True)
    disease = DiseaseSerializer(many=True, read_only=True)
    treatment = TreatmentSerializer(many=True, read_only=True)
    medicine = MedicineSerializer(many=True, read_only=True)
    doctor = DoctorSerializer(many=True, read_only=True)
    nurse = NurseSerializer(many=True, read_only=True)

    class Meta:
        model = Patient
        fields = ['pid', 'first_name', 'last_name', 'patient_id', 'email', 'mobile', 'age', 'gender', 
                  'address', 'blood_group', 'disease', 'treatment', 'date_of_addmission', 
                  'date_of_discharge', 'total_treatment_fees', 'advance_fees', 'remaining_fees', 
                  'medicine', 'doctor', 'nurse', 'room_bed', 'admission_type', 'is_discharged']

class PatientTimelineSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = PatientTimeline
        fields = ['patient', 'action_by', 'action']

    def create(self, validated_data):
        return PatientTimeline.objects.create(**validated_data)
           
class AddAppointmentSerializer(serializers.ModelSerializer):
    doctor = serializers.PrimaryKeyRelatedField(queryset=Staff.objects.filter(role__name='doctor'), many=True)
    class Meta:
        model = Appointment
        fields = ['first_name', 'last_name', 'mobile', 'age', 'gender', 'doctor', 'date', 'timing']

    def create(self, validated_data):
        doctor = validated_data.pop('doctor', [])
        appoint = Appointment.objects.create(**validated_data)
        appoint.doctor.add(*doctor)
        return appoint

class DisplayAppointmentDetailsSerializer(serializers.ModelSerializer):
    appoint_id = serializers.IntegerField(source='id', read_only=True)
    class Meta:
        model = Appointment
        fields = ['appoint_id', 'first_name', 'last_name', 'mobile', 'age', 'gender', 'doctor', 'date', 'timing']

class UpdateAppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['first_name', 'last_name', 'mobile', 'age', 'gender', 'doctor', 'date', 'timing']
        
    def update(self, instance, validated_data):
        instance = super().update(instance, validated_data)
        return instance
    
class AllAppointmentDetailsSerializer(serializers.ModelSerializer):
    doctor = DoctorSerializer(many=True, read_only=True)
    appoint_id = serializers.CharField(source='id')
    
    class Meta:
        model = Appointment
        fields = ['appoint_id', 'first_name', 'last_name', 'mobile', 'age', 'gender', 'doctor', 'date', 'timing']

class HospitalDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = ['id', 'hsp_name', 'hsp_address', 'hsp_city', 'hsp_pincode', 'hsp_state', 'hsp_mobile', 'working_hr']

class FillAppointmentDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['first_name', 'last_name', 'mobile', 'age', 'gender', 'doctor', 'date', 'timing']