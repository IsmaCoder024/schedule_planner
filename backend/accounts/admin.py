from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Account, User



# Register your models here.
admin.site.register(Account)
admin.site.register(User)