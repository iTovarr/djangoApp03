from django.db import models

class Pregunta(models.Model):
    texto_pregunta = models.CharField(max_length=200)
    
    def __str__(self):
        return self.texto_pregunta

class Candidato(models.Model):
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    votos = models.IntegerField(default=0)

    def __str__(self):
        return self.nombre
