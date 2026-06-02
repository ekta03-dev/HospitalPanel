import datetime
from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from hspapp.serializer import (FillPatientFormSerializer, GetPatientDetailsSerializer, EditPatientDetailsSerializer, 
                               DisplayPatientDetailsSerializer, AllPatientDetailsSerializer, AddAppointmentSerializer,
                               DisplayAppointmentDetailsSerializer, UpdateAppointmentSerializer, AllAppointmentDetailsSerializer, 
                               HospitalDetailsSerializer, FillAppointmentDetailsSerializer)
from hspapp.models import (Patient, Appointment, Hospital, RoomBedMapper, StaffRoster)
# from userapp.authentication import UserJWTAuthentication

def error_message(errors):
    for field, messages in errors.items():
        for message in messages:
            return f"{field}-{message}"
        
# Create your views here.
class PatientViewSet(GenericViewSet):
    # authentication_classes = [UserJWTAuthentication,]

    def get_serializer_class(self):
        if self.action == 'add-patient-form':
            return FillPatientFormSerializer
        return super().get_serializer_class()
    
    @action(detail=False, methods=['post'], url_name="", url_path="add-patient-form")
    def add_patient_form(self, request):
        serializer = FillPatientFormSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Form filled up successfully"}, status=status.HTTP_200_OK)
        else:
            return Response({"status": False, "message": error_message(serializer.errors)}, status=status.HTTP_400_BAD_REQUEST)
        
    @action(detail=False, methods=['post'], url_name="", url_path="get-patient-form")
    def get_patient_form(self, request):
        pid = request.data.get('pid')
        queryset = Patient.objects.filter(id=pid).last()
        serializer = GetPatientDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_name="", url_path="display-patient-form")
    def display_patient_form(self, request):
        pid = request.data.get('pid')
        queryset = Patient.objects.filter(id=pid).last()
        serializer = DisplayPatientDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_name="", url_path="edit-patient-form")
    def edit_patient_form(self, request):
        user = request.user
        pid = request.data.get('pid')
        print(user)
        queryset = Patient.objects.filter(id=pid).last()
        print(queryset)
        serializer = EditPatientDetailsSerializer(queryset, data=request.data, partial=True, context={"user": user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Form updated successfully"}, status=status.HTTP_200_OK)
        else:
            print(serializer.errors)
            return Response(
                {"status": False, "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )
        
    @action(detail=False, methods=['post'], url_path="all-patient-form")
    def all_patient_form(self, request):
        start_date = request.data.get('start_date')
        end_date = request.data.get('end_date')

        queryset = Patient.objects.all()

        if start_date and end_date:
            queryset = queryset.filter(
                created_on__date__range=[start_date, end_date]
            )
        elif start_date and (not end_date):
            queryset = queryset.filter(
                created_on__date=start_date
            )
        elif (not start_date) and end_date:
            queryset = queryset.filter(
                created_on__date=end_date
            )

        serializer = AllPatientDetailsSerializer(queryset, many=True)

        return Response({
            "status": True,
            "start_date": start_date,
            "end_date": end_date,
            "count": queryset.count(),
            "data": serializer.data
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="get-hsp-details")
    def get_hsp_details(self, request):
        queryset = Hospital.objects.all()
        serializer = HospitalDetailsSerializer(queryset, many=True)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
class AppointmentViewSet(GenericViewSet):

    @action(detail=False, methods=['post'], url_name="", url_path="add-appointment")
    def add_appointment(self, request):
        serializer = AddAppointmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Appointment added successfully"}, status=status.HTTP_200_OK)
        else:
            return Response({"status": False, "message": error_message(serializer.errors)}, status=status.HTTP_400_BAD_REQUEST)
        
    @action(detail=False, methods=['post'], url_name="", url_path="display-appointment")
    def display_appointment(self, request):
        appoint_id = request.data.get('appoint_id')
        queryset = Appointment.objects.filter(id=appoint_id).last()
        if not queryset:
            return Response({"error": "Appointment not found", "status": False}, status=400)
        serializer = DisplayAppointmentDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_name="", url_path="update-appointment")
    def update_appointment(self, request):
        appoint_id = request.data.get('appoint_id')
        queryset = Appointment.objects.filter(id=appoint_id).last()
        serializer = UpdateAppointmentSerializer(queryset, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated successfully"}, status=status.HTTP_200_OK)
        else:
            return Response({"status": False, "message": error_message(serializer.errors)}, status=status.HTTP_400_BAD_REQUEST)
        
    @action(detail=False, methods=['get'], url_name="", url_path="all-appointment")
    def all_appointment(self, request):
        queryset = Appointment.objects.all()
        serializer = AllAppointmentDetailsSerializer(queryset, many=True)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    # @action(detail=False, methods=['get'], url_name="", url_path="fill-appointment")
    # def fill_appointment(self, request):
    #     serializer = FillAppointmentDetailsSerializer(data=request.data)
    #     return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    

class DashboardViewSet(GenericViewSet):

    @action(detail=False, methods=['post'], url_name="dashboard-data", url_path="dashboard-data")
    def dashboard_data(self, request):

        patient_count = Patient.objects.filter(
            is_discharged=False
        ).count()

        appointment_count = Appointment.objects.count()

        active_doctors_count = StaffRoster.objects.filter(
            staff__role__name__icontains='doctor',
            date=datetime.date.today()
        ).count()

        occupied_bed = Patient.objects.filter(
            room_bed__isnull=False,
            is_discharged=False
        )

        occupied_bed_list = occupied_bed.values_list(
            'room_bed__id',
            flat=True
        )

        room_mapper = RoomBedMapper.objects.filter(
            bed__id__in=occupied_bed_list
        )

        total_beds = RoomBedMapper.objects.count()

        return Response(
            {
                "status": True,
                "data": {
                    "patients": patient_count,
                    "appointments": appointment_count,
                    "active_doctors": active_doctors_count,
                    "occupied_beds": occupied_bed.count(),
                    "unoccupied_beds": total_beds - occupied_bed.count()
                }
            },
            status=status.HTTP_200_OK
        )
