from appone.models import (Bed, Role, Specialization, Treatment, Disease, Medicine, Facility, Degree)
from hspapp.models import (Room, Staff, RoomBedMapper, Patient, Hospital, StaffRoster)
from rest_framework import serializers

class TreatmentDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['id', 'name']

class DiseaseDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disease
        fields = ['id', 'name']

class MedicineDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = ['id', 'name']

class BedDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomBedMapper
        fields = ['id']

class StaffDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['id', 'room_no']

class DrDropdownSerializer(serializers.ModelSerializer):
    degree_name = serializers.SerializerMethodField()
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    specialization_name = serializers.SerializerMethodField()
    class Meta:
        model = Staff
        fields = ['id', 'user', 'user_name', 'dr_code', 'degree', 'degree_name', 'specialization', 'specialization_name']

    def get_degree_name(self, obj):
        return [deg.name for deg in obj.degree.all()]
    
    def get_specialization_name(self, obj):
        return [specialization.name for specialization in obj.specialization.all()]

class NurseDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['id', 'user', 'dr_code', 'degree', 'specialization']

class RoomBedDropdownSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['id', 'user', 'dr_code', 'degree', 'specialization']

class FillPatientFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'patient_id', 'email', 'mobile', 'age', 'gender', 
                  'address', 'blood_group', 'disease', 'treatment', 'date_of_addmission', 'date_of_discharge'
                  'total_treatment_fees', 'advance_fees', 'remaining_fees', 'medicine', 'doctor', 'nurse',
                  'room_bed', 'admission_type', 'is_discharged']
        
    def create(self, validated_data):
        queryset = Patient.objects.get_or_create(patient_id=validated_data.get("patient_id", None), defaults={**validated_data})
        return queryset
    
class TopDrListSerializer(serializers.ModelSerializer):
    dr_name = serializers.ReadOnlyField(source='user.get_full_name')
    degree_name = serializers.SerializerMethodField()
    specialization_name = serializers.SerializerMethodField()

    class Meta:
        model = Staff
        fields = ['dr_name', 'degree_name', 'specialization_name']

    def get_degree_name(self, obj):
        return [deg.name for deg in obj.degree.all()]
    
    def get_specialization_name(self, obj):
        return [specialization.name for specialization in obj.specialization.all()]

class TopTreatmentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['name']

class FacilityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Facility
        fields = ['name']

class DegreeDemoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Degree
        fields = ['id', 'name']

class PatientDemoSerializer(serializers.ModelSerializer):
    doctor = serializers.SerializerMethodField()
    class Meta:
        model = Patient
        fields = ['id', 'first_name', 'last_name', 'doctor']

    def get_doctor(self, obj):
        query = Staff.objects.filter(role__name='doctor')
        return DoctorDemoSerializer(query, many=True).data

class DoctorDemoSerializer(serializers.ModelSerializer):
    degree = serializers.SerializerMethodField()
    class Meta:
        model = Staff
        fields = ['id', 'dr_code', 'degree']

    def get_degree(self, obj):
        query = Degree.objects.all()
        return DegreeDemoSerializer(query, many=True).data
    
class HospitalDetailSerializer(serializers.ModelSerializer):
    facilities = serializers.SerializerMethodField()
    class Meta:
        model = Hospital
        fields = ['id', 'hsp_name', 'facilities']

    def get_facilities(self, obj):
        facility_obj = Facility.objects.all()
        return FacilityDemoSerializer(facility_obj, many=True).data

class FacilityDemoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Facility
        fields = ['id', 'name']


class RoomDemoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'room_no']

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['patients'] = []
        ihds = instance.room_bed_mapper_room.all()
        for i in ihds:
            patient = Patient.objects.filter(room_bed=i).all()
            for p in patient:
                data['patients'].append({"patient_name": p.get_full_name()})
        return data
    

class AddStaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = [
            'user', 'role', 'age', 'address',
            'dob', 'degree', 'specialization', 'rank'
        ]

    def create(self, validated_data):
        degree_data = validated_data.pop('degree', [])
        specialization_data = validated_data.pop('specialization', [])

        user = validated_data.get('user')

        obj, created = Staff.objects.update_or_create(
            user=user,
            defaults=validated_data
        )

        # code generation
        code = f"code{obj.user.id}"

        if obj.role and obj.role.name == "doctor":
            obj.dr_code = code
        else:
            obj.other_code = code

        obj.save()

        if degree_data:
            obj.degree.set(degree_data)

        if specialization_data:
            obj.specialization.set(specialization_data)

        return obj

class GetRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name']
    
class GetDegreeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Degree
        fields = ['id', 'name']

class GetSpecializationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialization
        fields = ['id', 'name']
        
class GetStaffListSerializer(serializers.ModelSerializer):
    role = GetRoleSerializer()
    degree = GetDegreeSerializer(many=True)
    specialization = GetSpecializationSerializer(many=True)
    user = serializers.ReadOnlyField(source='user.get_full_name')

    class Meta:
        model = Staff
        fields = [
            'id',
            'user',
            'role',
            'age',
            'address',
            'dob',
            'degree',
            'specialization',
            'rank'
        ]


class EditStaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['user', 'role', 'age', 'address', 'dob', 'degree', 'specialization', 'rank']

class DisplayStaffDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = ['user', 'role', 'age', 'address', 'dob', 'degree', 'specialization', 'rank']


class AddRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['room_no', 'bed_capacity', 'is_occupied']

    def create(self, validated_data):
        req_user = self.context.get('user')
        validated_data['created_by'] = req_user
        return Room.objects.get_or_create(room_no=validated_data['room_no'], defaults=validated_data)
    
class GetRoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = [
            'id',
            'room_no',
            'bed_capacity',
            'is_occupied'
        ]


class EditRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'room_no', 'bed_capacity', 'is_occupied']

    # def create(self, validated_data):
    #     req_user = self.context.get('user')
    #     validated_data['created_by'] = req_user
    #     return Room.objects.get_or_create(room_no=validated_data['room_no'], 
    #                                        defaults=validated_data)
    
class AddBedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bed
        fields = ['bed_no', 'is_active']

    def create(self, validated_data):
        req_user = self.context.get('user')
        validated_data['created_by'] = req_user

        obj, created = Bed.objects.get_or_create(
            bed_no=validated_data['bed_no'],
            defaults=validated_data
        )
        return obj
    
class GetBedListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bed
        fields = ['id', 'bed_no', 'is_occupied', 'is_active']


class EditBedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bed
        fields = ['bed_no', 'is_occupied', 'is_active']

class DisplayRoomDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'room_no', 'bed_capacity', 'is_occupied']

class AddBedRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomBedMapper
        fields = ['room', 'bed', 'is_active']

    def create(self, validated_data):
        req_user = self.context.get('user')
        validated_data['created_by'] = req_user

        obj, created = RoomBedMapper.objects.get_or_create(
            room=validated_data['room'],
            bed=validated_data['bed'],
            defaults=validated_data
        )
        return obj
    
class GetBedRoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomBedMapper
        fields = ['id', 'room', 'bed', 'is_active']


class EditBedRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomBedMapper
        fields = ['room', 'bed', 'is_active']

    # def create(self, validated_data):
    #     req_user = self.context.get('user')
    #     validated_data['created_by'] = req_user
    #     return RoomBedMapper.objects.get_or_create(room=validated_data['room'], 
    #                                        defaults=validated_data)
    
class DisplayBedRoomDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomBedMapper
        fields = ['room', 'bed', 'is_active']


class AddStaffRosterSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffRoster
        fields = ['staff', 'date']

    def create(self, validated_data):
        req_user = self.context.get('user')
        validated_data['created_by'] = req_user

        obj, created = StaffRoster.objects.get_or_create(
            staff=validated_data['staff'],
            date=validated_data['date'],
            defaults=validated_data
        )
        return obj
    
class GetStaffRosterSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffRoster
        fields = ['id', 'staff', 'date', 'is_active']


class EditStaffRosterSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffRoster
        fields = ['staff', 'date', 'is_active']

    # def create(self, validated_data):
    #     req_user = self.context.get('user')
    #     validated_data['created_by'] = req_user
    #     return StaffRoster.objects.get_or_create(staff=validated_data['staff'], 
    #                                        date=validated_data['date'])
    
class StaffRosterDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffRoster
        fields = ['staff', 'date', 'is_active']

class AddDiseaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disease
        fields = ['name', 'is_active']

class GetDiseaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disease
        fields = ['name', 'is_active']

class EditDiseaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disease
        fields = ['name', 'is_active']

    def update(self, instance, validated_data):
        return super().update(instance, validated_data)
    
class AddTreatmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['name', 'rank', 'is_active']

class GetTreatmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['id', 'name', 'rank', 'is_active']
        
class EditTreatmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['name', 'rank', 'is_active']
        
    def update(self, instance, validated_data):
        return super().update(instance, validated_data)
    
class TreatmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = ['name', 'is_active']

    def create(self, validated_data):
        return super().create(validated_data)
        
    def update(self, instance, validated_data):
        return super().update(instance, validated_data)
    
class AddMedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = ['id', 'name', 'is_active']


class GetMedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = ['id', 'name', 'is_active']