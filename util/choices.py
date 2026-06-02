from djchoices import DjangoChoices, ChoiceItem


class GenderChoices(DjangoChoices):
    """
    Gender Choices
    """
    MALE = ChoiceItem("male", "Male")
    FEMALE = ChoiceItem("female", "Female")
    OTHER = ChoiceItem("other", "Other")

class BloodGroupChoices(DjangoChoices):
    """
    Blood Group Choices
    """
    A_POSITIVE = ChoiceItem("A+", "A+")
    A_NEGATIVE = ChoiceItem("A-", "A-")
    B_POSITIVE = ChoiceItem("B+", "B+")
    B_NEGATIVE = ChoiceItem("B-", "B-")
    O_POSITIVE = ChoiceItem("O+", "O+")
    O_NEGATIVE = ChoiceItem("O-", "O-")
    AB_POSITIVE = ChoiceItem("AB+", "AB+")
    AB_NEGATIVE = ChoiceItem("AB-", "AB-")

class AdmissionTypeChoices(DjangoChoices):
    """
    Admission Type Choices
    """
    EMERGENCY = ChoiceItem("emergency", "Emergency")
    SCHEDULED = ChoiceItem("scheduled", "Scheduled")

# class RoleChoices(DjangoChoices):
#     """
#     Role Choices
#     """
#     DOCTOR = ChoiceItem("doctor", "Doctor")
#     NURSE = ChoiceItem("nurse", "Nurse")