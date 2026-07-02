from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse
from .models import Employe
from .forms import EmployeForm
from django.core.paginator import Paginator
import csv
import datetime

def liste_employes(request):
    employes_list = Employe.objects.all()

    # Recherche
    search_query = request.GET.get('q', '')
    if search_query:
        employes_list = employes_list.filter(
            nom__icontains=search_query
        ) | employes_list.filter(
            email__icontains=search_query
        ) | employes_list.filter(
            poste__icontains=search_query
        )

    # Pagination
    paginator = Paginator(employes_list, 10)
    page_number = request.GET.get('page')
    employes = paginator.get_page(page_number)

    return render(request, 'employe/liste.html', {
        'employes': employes,
        'search_query': search_query
    })

def details_employe(request, id):
    employe = get_object_or_404(Employe, id=id)
    return render(request, 'employe/details.html', {'employe': employe})

def ajouter_employe(request):
    form = EmployeForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect("liste_employes")
    return render(request, 'employe/formulaire.html', {'form': form})

def modifier_employe(request, id):
    employe = get_object_or_404(Employe, id=id)
    form = EmployeForm(request.POST or None, request.FILES or None, instance=employe)
    if form.is_valid():
        form.save()
        return redirect('liste_employes')
    return render(request, 'employe/formulaire.html', {'form': form})

def supprimer_employe(request, id):
    employe = get_object_or_404(Employe, id=id)
    if request.method == "POST":
        employe.delete()
        return redirect('liste_employes')
    return render(request, 'employe/confirmer_suppression.html', {'employe': employe})

def exporter_csv(request):
    employes = Employe.objects.all()
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="employes_{datetime.date.today()}.csv"'

    writer = csv.writer(response)
    writer.writerow(['Nom', 'Email', 'Poste', 'Salaire'])
    for emp in employes:
        writer.writerow([emp.nom, emp.email, emp.poste, emp.salaire])

    return response