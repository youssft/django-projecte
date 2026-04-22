from django.urls import path
from . import views

urlpatterns = [
    path('clients/', views.liste_clients, name='clients'),
    path('produits/', views.liste_produits, name='produits'),
    path('commandes/', views.liste_commandes, name='commandes'),
    path('details/', views.liste_details, name='details'),  # FIX: was list_details

    # FIX: specific paths BEFORE dynamic <str:id_client> to avoid conflict
    path('client/ajouter/', views.ajouter_client, name='ajouter_client'),

    path('client/<str:id_client>/', views.client_commandes, name='client_commandes'),

    # URLs pour les Produits
    path('commande/ajouter/', views.ajouter_commande, name='ajouter_commande'),
    path('produit/ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('detail/ajouter/', views.ajouter_detail, name='ajouter_detail'),

    
    path('update/<int:ob>/<str:pk>/<str:pk2>/', views.update, name="update"),
    path('delete/<int:ob>/<str:pk>/<str:pk2>/', views.delete, name="delete"),
]