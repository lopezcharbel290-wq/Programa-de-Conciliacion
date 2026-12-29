from django.db import models
#Importanción de la tabla de usuarios de Django
from django.conf import settings


#Modelo 1: Periodo

#Modelo que representan el mes o bimestre actual que se esta revisando
class Periodo(models.Model):

    TIPOS = [
        ("mensual", "Mensual"),
        ("bimestral", "Bimestral")
    ]

    #Columnas
    tipo = models.CharField(max_length=10, choices=TIPOS)
    year = models.PositiveBigIntegerField() #Numero entero que no puede ser negativo
    numero = models.PositiveSmallIntegerField() #El mes (1-12) o bimestre (1 a 6)

    #Función para que no exista dos veces el mismo periodo, uso de clase Meta

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["tipo", "year", "numero"], name="periodo_unico"),
        ]

    #Función para que cada periodo muestre su tipo, su año y su numero 
    def __str__(self):
        return f"{self.tipo} ({self.year}) ({self.numero})"

#Modelo 2: 
#Modelo que representa el registro de cada archivo que sube la contadora 
class ArchivoCargado(models.Model):

    TIPOS = [
        ("ema", "EMA"),
        ("eba", "EBA"),
        ( "sua", "SUA"),
        ("nomina", "Nomina"),
        ("cfdi", "CFDI"),
    ]

    #Columnas
    tipo = models.CharField(max_length=20, choices=TIPOS)
    periodo = models.ForeignKey(Periodo, on_delete=models.PROTECT) #No permite borrar un periodo que ya tiene archivos, asi no se pierde rastro de que se subio y cuando
    fecha_carga = models.DateTimeField(auto_now_add=True)
    subido_por = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT) #Saber quien subio cada archivo

    #Función que muestra cada datos con su información correspondiente
    def __str__(self):
        return f"{self.tipo} ({self.periodo}) ({self.fecha_carga}) ({self.subido_por})"

    class Meta:
            verbose_name =  "Archivo Cargado"
            verbose_name_plural = "Archivos Cargados"

