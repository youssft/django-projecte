from django.shortcuts import render, get_object_or_404, redirect
from .models import Client, Commande, Produit, Detail
from .forms import ClientForm, ClientForm1, ProduitForm, CommandeForm, DetailForm


def liste_clients(request):
    data_clients = Client.objects.all()
    return render(request, 'Boutique/clients.html', {'clients': data_clients})


def liste_produits(request):
    data_produits = Produit.objects.all()
    return render(request, 'Boutique/produits.html', {'produits': data_produits})


def liste_commandes(request):
    data_commandes = Commande.objects.select_related('client').all()
    return render(request, 'Boutique/commandes.html', {'commandes': data_commandes})


def liste_details(request):  # FIX: was list_details (missing 'e')
    data_details = Detail.objects.select_related('commande', 'produit').all()
    return render(request, 'Boutique/details.html', {'details': data_details})


def client_commandes(request, id_client):
    client = get_object_or_404(Client, ncli=id_client)
    commandes = Commande.objects.filter(client=client).prefetch_related('lignes__produit')
    return render(request, 'Boutique/client_commandes.html', {
        'client': client,
        'commandes': commandes
    })


def ajouter_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()  # FIX: now works because ClientForm is a ModelForm
            return redirect('clients')
    else:
        form = ClientForm()
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Ajouter un Client"})


def modifier_client(request, pk):
    client = get_object_or_404(Client, ncli=pk)
    if request.method == "POST":
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect('clients')
    else:
        form = ClientForm(instance=client)
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Modifier Client"})


def supprimer_client(request, pk):
    client = get_object_or_404(Client, ncli=pk)
    if request.method == "POST":
        client.delete()
        return redirect('clients')
    return render(request, 'Boutique/delete_confirm.html', {'objet': client, 'type': "le client"})


def ajouter_produit(request):
    if request.method == "POST":
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produits')
    else:
        form = ProduitForm()
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Ajouter un Produit"})


# def modifier_produit(request, pk):
#     produit = get_object_or_404(Produit, npro=pk)
#     if request.method == "POST":
#         form = ProduitForm(request.POST, instance=produit)
#         if form.is_valid():
#             form.save()
#             return redirect('produits')
#     else:
#         form = ProduitForm(instance=produit)
#     return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Modifier Produit"})


# def supprimer_produit(request, pk):
#     produit = get_object_or_404(Produit, npro=pk)
#     if request.method == "POST":
#         produit.delete()
#         return redirect('produits')
#     return render(request, 'Boutique/delete_confirm.html', {'objet': produit, 'type': "le produit"})


def ajouter_commande(request):
    if request.method == "POST":
        form = CommandeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("commandes")
    else:
        form = CommandeForm()
    return render(request, "Boutique/forms.html", {"form": form, "titre": "Ajouter une Commande"})


# def modifier_commande(request, pk):
#     commande = get_object_or_404(Commande, ncom=int(pk))
#     if request.method == "POST":
#         form = CommandeForm(request.POST, instance=commande)
#         if form.is_valid():
#             form.save()
#             return redirect('commandes')
#     else:
#         form = CommandeForm(instance=commande)
#     return render(request, 'Boutique/forms.html', {'form': form, 'titre': f"Modifier la Commande n°{pk}"})


# def supprimer_commande(request, pk):
#     commande = get_object_or_404(Commande, ncom=int(pk))
#     if request.method == "POST":
#         commande.delete()
#         return redirect('commandes')
#     return render(request, 'Boutique/delete_confirm.html', {'objet': commande, 'type': "la commande"})

def ajouter_detail(request):
    if request.method == "POST":
        form = DetailForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('details')
    else:
        form = DetailForm()
    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Ajouter un Détail"})
# def modifier_detail(request, ncom, npro):
#     detail = get_object_or_404(Detail, commande_id=ncom, produit_id=npro)
#     if request.method == "POST":
#         form = DetailForm(request.POST, instance=detail)
#         if form.is_valid():
#             form.save()
#             return redirect('details')
#     else:
#         form = DetailForm(instance=detail)
#     return render(request, 'Boutique/forms.html', {'form': form, 'titre': f"Modifier Ligne (Com: {ncom}, Prod: {npro})"})


# def supprimer_detail(request, ncom, npro):
#     detail = get_object_or_404(Detail, commande_id=ncom, produit_id=npro)
#     if request.method == "POST":
#         detail.delete()
#         return redirect('details')
#     return render(request, 'Boutique/delete_confirm.html', {'objet': detail, 'type': "cette ligne de commande"})


def update(request, ob, pk, pk2):
    config = {
        0: (Client, ClientForm1, 'ncli', 'clients'),
        1: (Commande, CommandeForm, 'ncom', 'commandes'),
        3: (Produit, ProduitForm, 'npro', 'produits'),
    }

    if ob == 2:
        instance = get_object_or_404(Detail, commande_id=int(pk), produit_id=pk2)
        form_class = DetailForm
        redir = 'details'
    else:
        model, form_class, pk_field, redir = config[ob]
        lookup_value = int(pk) if ob == 1 else pk
        instance = get_object_or_404(model, **{pk_field: lookup_value})

    if request.method == "POST":
        form = form_class(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect(redir)
    else:
        form = form_class(instance=instance)

    return render(request, 'Boutique/forms.html', {'form': form, 'titre': "Modification"})


def delete(request, ob, pk, pk2):
    if ob == 0:
        obj = get_object_or_404(Client, ncli=pk)
        redir = 'clients'
    elif ob == 1:
        obj = get_object_or_404(Commande, ncom=int(pk))
        redir = 'commandes'
    elif ob == 2:
        obj = get_object_or_404(Detail, commande_id=int(pk), produit_id=pk2)
        redir = 'details'
    else:
        obj = get_object_or_404(Produit, npro=pk)
        redir = 'produits'

    if request.method == "POST":
        obj.delete()
        return redirect(redir)

    return render(request, 'Boutique/delete_confirm.html', {'objet': obj, 'type': "cet élément"})

# to search for a client 
def liste_clients(request):
    query = request.GET.get('q', '')
    print(f"DEBUG query = '{query}'")  # check in terminal
    
    if query:
        data_clients = Client.objects.filter(nom__icontains=query)
        print(f"DEBUG results = {data_clients.count()}")  # check count
    else:
        data_clients = Client.objects.all()
    
    return render(request, 'Boutique/clients.html', {
        'clients': data_clients,
        'query': query
    })