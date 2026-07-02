from django import forms
from .models import Employe


class EmployeForm(forms.ModelForm) :
    class Meta :
        model = Employe
        fields = ['nom', 'email' ,'poste' ,'salaire', 'photo']
        widgets = {
            'nom':forms.TextInput(attrs= {
                'class':'input w-full',
                'placeholder':'Nom'
            }),
            'email':forms.TextInput(attrs= {
                'class':'input w-full',
                'placeholder':'Email'
            }),
            'poste':forms.TextInput(attrs= {
                'class':'input w-full',
                'placeholder':'Poste'
            }),
            'salaire':forms.TextInput(attrs= {
                'class':'input w-full',
                'placeholder':'Salaire'
            }),
            'photo':forms.FileInput(attrs= {
                'class':'file-input file-input-bordered w-full',
                'accept':'image/*'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and Employe.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Un employé avec cet email existe déjà.")
        return email

    def clean_salaire(self):
        salaire = self.cleaned_data.get('salaire')
        if salaire and salaire < 0:
            raise forms.ValidationError("Le salaire ne peut pas être négatif.")
        return salaire

    def clean_nom(self):
        nom = self.cleaned_data.get('nom')
        if nom and len(nom) < 2:
            raise forms.ValidationError("Le nom doit contenir au moins 2 caractères.")
        return nom