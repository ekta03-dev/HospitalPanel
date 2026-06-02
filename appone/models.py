from django.db import models
from util.model_mixin import BasicTimeStamp
from django.utils.translation import gettext_lazy as _

# Create your models here.
class Role(BasicTimeStamp):
    name = models.CharField(null=True, blank=True, max_length=50)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Role')
        verbose_name_plural = _('Roles')

    def __str__(self):
        return f"{self.name}"
    
class Treatment(BasicTimeStamp):
    name = models.CharField(null=True, blank=True, max_length=255)
    object_id = models.CharField(null=True, blank=True, max_length=50)
    rank = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Treatment')
        verbose_name_plural = _('Treatments')

    def __str__(self):
        return f"{self.name}"

class Disease(BasicTimeStamp):
    name = models.CharField(null=True, blank=True, max_length=255)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Disease')
        verbose_name_plural = _('Disease')

    def __str__(self):
        return f"{self.name}"
    
class Medicine(BasicTimeStamp):
    name = models.CharField(null=True, blank=True, max_length=255)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Medicine')
        verbose_name_plural = _('Medicines')

    def __str__(self):
        return f"{self.name}"

class Bed(BasicTimeStamp):
    bed_no = models.CharField(null=True, blank=True, max_length=100)
    is_occupied = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Bed')
        verbose_name_plural = _('Beds')

    def __str__(self):
        return f"{self.bed_no}"
    
class Specialization(BasicTimeStamp):
    name= models.CharField(null=True, blank=True, max_length=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Specialization')
        verbose_name_plural = _('Specializations')

    def __str__(self):
        return f"{self.name}"
    
class Degree(BasicTimeStamp):
    name= models.CharField(null=True, blank=True, max_length=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Degree')
        verbose_name_plural = _('Degrees')

    def __str__(self):
        return f"{self.name}"
    
class Facility(BasicTimeStamp):
    name= models.CharField(null=True, blank=True, max_length=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _('Facility')
        verbose_name_plural = _('Facilities')

    def __str__(self):
        return f"{self.name}"