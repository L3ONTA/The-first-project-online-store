from django.contrib import admin
from .models import Item, ShoppingCartItem, CustomUser

#admin.site.register(Item)
admin.site.register(ShoppingCartItem)
admin.site.register(CustomUser)

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("name", "quantity", "price")
    search_fields = ("name", "release_date", "genre")
    list_filter = ("genre", "price")