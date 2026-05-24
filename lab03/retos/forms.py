from django import forms
from .models import Pregunta, Candidato

class PreguntaForm(forms.ModelForm):
    class Meta:
        model = Pregunta
        fields = ['texto_pregunta']
    
    # VALIDACIÓN: No permitir preguntas vacías
    def clean_texto_pregunta(self):
        data = self.cleaned_data.get('texto_pregunta')
        if not data or len(data.strip()) == 0:
            raise forms.ValidationError("La pregunta no puede estar vacía.")
        return data

class CandidatoForm(forms.ModelForm):
    class Meta:
        model = Candidato
        fields = ['pregunta', 'nombre']
