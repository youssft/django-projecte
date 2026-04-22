from django.contrib import admin
from.models import Client, Produit, Commande, Detail

admin.site.register(Client)
#admin.site.register(Commande)

admin.site.register(Produit)
admin.site.register(Detail)
# Register your models here.
class Detaillnline(admin.TabularInline):
    model = Detail
    extra =1 
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('ncom','client','datecom')
    inlines = [Detaillnline]
admin.site.register(Commande, CommandeAdmin)