from django import forms
from .models import Client, Produit, Commande, Detail

# Formulaire manuel (standard) pour Client (used in ajouter_client)
# class ClientForm(forms.ModelForm):  # FIX: changed to ModelForm so .save() works
#     class Meta:
#         model = Client
#         fields = '__all__'
# class ClientForm(forms.Form):
#     ncli = forms.CharField(label="Numero Client" , max_length=10, )
#     nom = forms.CharField(label="Nom complet",max_length=100)
#     adresse = forms.CharField(  label="Adresse",max_length=200)
#     localite = forms.CharField( label="Localité" ,max_length=100)
#     cat = forms.CharField(label="Catégorie" ,max_length=2, required=False)
#     compte = forms.DecimalField(label="Compte", max_digits=10, decimal_places=2)
# ModelForm versions
class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'

class ClientForm1(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'

class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = '__all__'

class CommandeForm(forms.ModelForm):
    class Meta:
        model = Commande
        fields = '__all__'

class DetailForm(forms.ModelForm):
    class Meta:
        model = Detail
        fields = '__all__'