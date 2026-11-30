from django.contrib import admin
from django.contrib.admin import display
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.db.models import Count

admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'date_joined', 'last_login', 'app_count')
    ordering = ('-date_joined',)

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_app_count=Count('application'))

    @display(ordering='_app_count', description='Applications')
    def app_count(self, obj):
        return obj._app_count