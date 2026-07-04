from django import forms
from .models import Evento, Inscricao, Local, Categoria

class EventoForm(forms.ModelForm):
    nome_evento = forms.CharField(
        max_length=200, 
        label="Nome do Evento:",
        widget=forms.TextInput(attrs={'placeholder': 'Digite...', 'id': 'nome_evento'})
    )
    participantes = forms.IntegerField(
        label="Quantos Participantes?",
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Digite...', 'id': 'participantes'})
    )
    tipo_evento = forms.CharField(
        max_length=100, 
        label="Tipo de Evento:",
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Digite...', 'id': 'tipo_evento'})
    )
    modalidade = forms.CharField(
        max_length=100, 
        label="Seu Evento é Presencial, Remoto ou Híbrido?",
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Digite...', 'id': 'modalidade'})
    )

    class Meta:
        model = Evento
        fields = ['nome_evento', 'participantes', 'tipo_evento', 'modalidade']

    def save(self, commit=True):
        """ Sobrescrevemos o salvamento para traduzir os campos do Front para as colunas do Banco """
        evento = super().save(commit=False)
        evento.titulo = self.cleaned_data['nome_evento']
        evento.limite_participantes = self.cleaned_data['participantes']
        evento.categoria_texto = self.cleaned_data['tipo_evento']
        evento.modalidade = self.cleaned_data['modalidade']
        
        if commit:
            evento.save()
        return evento
class InscricaoForm(forms.ModelForm):
    class Meta:
        model = Inscricao
        fields = ['evento', 'usuario', 'status']

class LocalForm(forms.ModelForm):
    class Meta:
        model = Local
        fields = ['nome', 'endereco', 'capacidade']

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome']