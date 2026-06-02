from django.contrib import admin
from userapp.models import User

# Register your models here.
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('first_name' , 'email', 'mobile','role')
    search_fields = ('mobile','first_name','last_name','role__name')