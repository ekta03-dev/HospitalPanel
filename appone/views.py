from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from appone.models import (Bed, Degree, Role, Specialization, Treatment, Disease, Medicine, Facility)
from hspapp.models import (Room, Staff, RoomBedMapper, Patient, Hospital, StaffRoster)
from appone.serializer import (AddBedRoomSerializer, AddBedSerializer, AddDiseaseSerializer, AddMedicineSerializer, AddRoomSerializer, AddStaffRosterSerializer, AddStaffSerializer, AddTreatmentSerializer, DisplayBedRoomDetailsSerializer, DisplayRoomDetailsSerializer, DisplayStaffDetailsSerializer, EditBedRoomSerializer, EditBedSerializer, EditDiseaseSerializer, EditRoomSerializer, EditStaffRosterSerializer, EditStaffSerializer, EditTreatmentSerializer, GetBedListSerializer, GetBedRoomListSerializer, GetDegreeSerializer, GetDiseaseSerializer, GetMedicineSerializer, GetRoleSerializer, GetRoomListSerializer, GetSpecializationSerializer, GetStaffListSerializer, GetStaffRosterSerializer, GetTreatmentSerializer, StaffRosterDetailsSerializer, TreatmentDropdownSerializer, DiseaseDropdownSerializer, MedicineDropdownSerializer, 
                               RoomBedDropdownSerializer, DrDropdownSerializer, NurseDropdownSerializer, TopDrListSerializer,
                               TopTreatmentListSerializer, FacilityListSerializer, PatientDemoSerializer, HospitalDetailSerializer,
                               RoomDemoSerializer, TreatmentSerializer)

from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
def error_message(errors):
    for field, messages in errors.items():
        for message in messages:
            return f"{field}-{message}"
# Create your views here.

class DropdownViewSet(GenericViewSet):

    @action(detail=False, methods=['get'], url_name="", url_path="treatment-dropdown")
    def treatment_dropdown(self, request):
        queryset = Treatment.objects.filter(is_active=True)
        serializer = TreatmentDropdownSerializer(queryset, many=True)
        return Response({"status":True, "data":serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="disease-dropdown")
    def disease_dropdown(self, request):
        queryset = Disease.objects.filter(is_active=True)
        serializer = DiseaseDropdownSerializer(queryset, many=True)
        return Response({"status":True, "data":serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="medicine-dropdown")
    def medicine_dropdown(self, request):
        queryset = Medicine.objects.filter(is_active=True)
        serializer = MedicineDropdownSerializer(queryset, many=True)
        return Response({"status":True, "data":serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="room-bed-dropdown")
    def room_bed_dropdown(self, request):
        queryset = RoomBedMapper.objects.filter(is_active=True)
        serializer = RoomBedDropdownSerializer(queryset, many=True)
        return Response({"status":True, "data":serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="dr-dropdown")
    def dr_dropdown(self, request):
        queryset = Staff.objects.filter(role__name__iexact='doctor', is_active=True)
        serializer = DrDropdownSerializer(queryset, many=True)
        return Response({"status":True, "data":serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="nurse-dropdown")
    def nurse_dropdown(self, request):
        queryset = Staff.objects.filter(role__name__iexact='nurse', is_active=True)
        serializer = NurseDropdownSerializer(queryset, many=True)
        return Response({"status":True, "data":serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_path="user-dropdown")
    def user_dropdown(self, request):
        obj = Staff.objects.all()
        serializer = GetStaffListSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['get'], url_path="role-dropdown")
    def role_dropdown(self, request):
        obj = Role.objects.filter(is_active=True)
        serializer = GetRoleSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['get'], url_path="degree-dropdown")
    def degree_dropdown(self, request):
        obj = Degree.objects.filter(is_active=True)
        serializer = GetDegreeSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['get'], url_path="specialization-dropdown")
    def specialization_dropdown(self, request):
        obj = Specialization.objects.filter(is_active=True)
        serializer = GetSpecializationSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)

    
class ListViewSet(GenericViewSet):

    @action(detail=False, methods=['get'], url_name="", url_path="top-dr-list")
    def top_dr_list(self, request):
        queryset = Staff.objects.filter(role__name__iexact='doctor', rank__gte=1, rank__lte=10).order_by('rank').all()
        serializer = TopDrListSerializer(queryset, many=True)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="top-treatment-list")
    def top_treatment_list(self, request):
        queryset = Treatment.objects.filter(rank__gte=1, rank__lte=10).order_by('rank').all()
        serializer = TopTreatmentListSerializer(queryset, many=True)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'], url_name="", url_path="top-facility-list")
    def top_facility_list(self, request):
        queryset = Facility.objects.order_by('id').all()
        serializer = FacilityListSerializer(queryset, many=True)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
class MasterViewSet(GenericViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    
    
    @action(detail=False, methods=['post'], url_path="add-bed")
    def add_bed(self, request):
        user = request.user
        serializer = AddBedSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-bed-list")
    def get_bed_list(self, request):
        obj = Bed.objects.all()
        serializer = GetBedListSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-bed")
    def edit_bed(self, request):
        bed_id = request.data.get('id')
        obj = Bed.objects.filter(id=bed_id).last()
        serializer = EditBedSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="display-bed-detail")
    def display_bed_detail(self, request):
        bed_id = request.data.get('id')
        queryset = Bed.objects.filter(id=bed_id).last()
        serializer = GetBedListSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_path="add-room")
    def add_room(self, request):
        user = request.user
        serializer = AddRoomSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-room-list")
    def get_room_list(self, request):
        obj = Room.objects.all()
        serializer = GetRoomListSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-room")
    def edit_room(self, request):
        room_id = request.data.get('id')
        obj = Room.objects.filter(id=room_id).last()
        serializer = EditRoomSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="display-room-detail")
    def display_room_detail(self, request):
        room_id = request.data.get('id')
        queryset = Room.objects.filter(id=room_id).last()
        serializer = DisplayRoomDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_path="add-bed-rooms")
    def add_bed_room(self, request):
        user = request.user
        serializer = AddBedRoomSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
        
    @action(detail=False, methods=['get'], url_path="get-bed-room-list")
    def get_bed_room_list(self, request):
        obj = RoomBedMapper.objects.all()
        serializer = GetBedRoomListSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-bed-room")
    def edit_bed_room(self, request):
        bed_id = request.data.get('id')
        obj = RoomBedMapper.objects.filter(id=bed_id).last()
        serializer = EditBedRoomSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="display-bed-room-detail")
    def display_bed_room_detail(self, request):
        bed_id = request.data.get('id')
        queryset = RoomBedMapper.objects.filter(id=bed_id).last()
        serializer = DisplayBedRoomDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
        
    @action(detail=False, methods=['post'], url_path="add-staff")
    def add_staff(self, request):
        user = request.user
        serializer = AddStaffSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-staff-list")
    def get_staff_list(self, request):
        obj = obj = Staff.objects.select_related(
            'user',
            'role'
        ).prefetch_related(
            'degree',
            'specialization'
        )
        serializer = GetStaffListSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-staff")
    def edit_staff(self, request):
        staff_id = request.data.get('id')
        obj = Staff.objects.filter(id=staff_id).last()
        serializer = EditStaffSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="display-staff-detail")
    def display_staff_detail(self, request):
        staff_id = request.data.get('id')
        queryset = Staff.objects.filter(id=staff_id).last()
        serializer = DisplayStaffDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_path="add-staff-roster")
    def add_staff_roster(self, request):
        user = request.user
        serializer = AddStaffRosterSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-staff-roster")
    def get_staff_roster(self, request):
        obj = StaffRoster.objects.all()
        serializer = GetStaffRosterSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-staff-roster")
    def edit_staff_roster(self, request):
        bed_id = request.data.get('id')
        obj = StaffRoster.objects.filter(id=bed_id).last()
        serializer = EditStaffRosterSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="staff-roster-detail")
    def staff_roster_detail(self, request):
        bed_id = request.data.get('id')
        queryset = StaffRoster.objects.filter(id=bed_id).last()
        serializer = StaffRosterDetailsSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_path="add-disease")
    def add_disease(self, request):
        user = request.user
        serializer = AddDiseaseSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-disease")
    def get_disease(self, request):
        obj = Disease.objects.all()
        serializer = GetDiseaseSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-disease")
    def edit_disease(self, request):
        bed_id = request.data.get('id')
        obj = Disease.objects.filter(id=bed_id).last()
        serializer = EditDiseaseSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="disease-detail")
    def disease_detail(self, request):
        bed_id = request.data.get('id')
        queryset = Disease.objects.filter(id=bed_id).last()
        serializer = GetDiseaseSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)
    

    @action(detail=False, methods=['post'], url_path="add-treatment")
    def add_treatment(self, request):
        user = request.user
        serializer = AddTreatmentSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-treatment")
    def get_treatment(self, request):
        obj = Treatment.objects.all()
        serializer = GetTreatmentSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-treatment")
    def edit_treatment(self, request):
        bed_id = request.data.get('id')
        obj = Treatment.objects.filter(id=bed_id).last()
        serializer = EditTreatmentSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="treatment-detail")
    def treatment_detail(self, request):
        bed_id = request.data.get('id')
        queryset = Treatment.objects.filter(id=bed_id).last()
        serializer = GetTreatmentSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], url_path="add-medicine")
    def add_medicine(self, request):
        user = request.user
        serializer = AddMedicineSerializer(data=request.data, context={'user': user})
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Created Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)
    
    @action(detail=False, methods=['get'], url_path="get-medicine")
    def get_medicine(self, request):
        obj = Medicine.objects.all()
        serializer = GetMedicineSerializer(obj, many=True)
        return Response({"status": True, "data": serializer.data}, status=200)
    
    @action(detail=False, methods=['post'], url_path="edit-medicine")
    def edit_medicine(self, request):
        bed_id = request.data.get('id')
        obj = Medicine.objects.filter(id=bed_id).last()
        serializer = AddMedicineSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "message": "Updated Successfully"}, status=200)
        else:
            return Response({"status": False}, status=400)

    @action(detail=False, methods=['post'], url_name="", url_path="medicine-detail")
    def medicine_detail(self, request):
        bed_id = request.data.get('id')
        queryset = Medicine.objects.filter(id=bed_id).last()
        serializer = GetMedicineSerializer(queryset)
        return Response({"status": True, "data": serializer.data}, status=status.HTTP_200_OK)