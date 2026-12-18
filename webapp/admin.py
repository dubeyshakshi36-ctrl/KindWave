from django.contrib import admin
from .models import Contact 
from .models import Donate
from .models import Register

admin.site.register(Contact)
admin.site.register(Register)



@admin.register(Donate)
class DonateAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'email',
        'donate_amount',
        'created_at',
    )
    ordering = ('-created_at',)
