from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.utils.translation import gettext_lazy as _
from util.model_mixin import BasicTimeStamp
from appone.models import Role

# Create your models here.
class User(AbstractUser, BasicTimeStamp):
    email = models.EmailField(_("email address"), unique=True,error_messages={        
        'unique': _("A user with this email address already exists."),
    })
    mobile = models.CharField(unique=False, null=True, max_length=15, validators=[RegexValidator(regex="^\d{10}$")])
    role = models.ForeignKey(Role, related_name='user_role', on_delete=models.CASCADE, null=True,blank = True)
    otp_secret = models.CharField(max_length=32, default='', blank=True, null=True)

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )

    class Meta:
        verbose_name = _('User')
        verbose_name_plural = _('Users')

    def __str__(self):
        return f"{self.get_full_name()} | {self.role.name}" if self.role else f"{self.get_full_name()}"

    def has_permission(self, permission_codename):
        for group in self.groups.all():
            if group.permissions.filter(codename__in=permission_codename).exists():
                return True

        return self.user_permissions.filter(codename__in=permission_codename).exists() or \
               self.is_superuser
    
    def save(self, *args, **kwargs) -> None:
        if not self.pk and not self.is_superuser:
            self.set_password(self.password)
        return super().save(*args, **kwargs)