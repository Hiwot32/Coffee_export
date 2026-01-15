from django.contrib import admin
from .models import CoffeeType, User,Employee,Order,Quantity,Destination

# Register your models here.
admin.site.register(CoffeeType),
admin.site.register(User),
admin.site.register(Employee),
admin.site.register(Order),
admin.site.register(Quantity),
admin.site.register(Destination)
