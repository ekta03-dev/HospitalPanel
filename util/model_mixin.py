from django.db import models

class BasicTimeStamp(models.Model):
    created_by = models.ForeignKey('userapp.User', related_name='%(class)s_created', on_delete=models.CASCADE, null=True, blank=True)
    created_on = models.DateTimeField(auto_now_add=True, null=True)
    updated_by = models.ForeignKey('userapp.User', related_name='%(class)s_updated', on_delete=models.CASCADE, null=True, blank=True)
    updated_on = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        abstract = True