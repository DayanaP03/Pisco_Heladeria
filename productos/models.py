from django.db import models

class Sabores(models.Model):
    
    codigopro = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.codigopro

class Productos(models.Model):
    sabores = models.ForeignKey(Sabores, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=120)
    codigo = models.CharField(max_length=50, unique=True)

    precio = models.DecimalField(max_digits=10, decimal_places=2)
    costo = models.IntegerField(default=0)
    estado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sabores.codigopro} {self.nombre}"
    

