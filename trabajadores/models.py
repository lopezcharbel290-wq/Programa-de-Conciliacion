from django.db import models
#Libreria para crear validación de formato
from django.core.validators import RegexValidator

#Creación de validadores 
#Primer texto es el molde, el segundo el mensaje que vera la contadora si se equivoca
validar_nss = RegexValidator(r"^\d{11}$", "El NSS debe tener exactamente 11 digitos.")
validar_curp = RegexValidator(r"^[A-Z0-9]{18}$", "El CURP debe tener 18 caracteres (letras mayúsculas y números)")
validar_rfc = RegexValidator(r"^[A-Z]{4}\d{6}[A-Z0-9]{3}$", "El RFC debe tener 4 letras, 6 dígitos y 3 caracteres de homoclave")
# Tabla 1: Datos de los trabajadores
class Trabajador(models.Model): #Forma de decir, esta es un tabla de "trabajadores"

    #Tipos de estados posibles para la tabla
    ESTADOS = [
        ("activo", "Activo"),
        ("baja", "Baja"),
    ]

    nombre = models.CharField(max_length=200) #Columna que guarda el nombre 
    nss = models.CharField(max_length=11, unique=True, validators=[validar_nss] ) #Columna del nss
    curp = models.CharField(max_length=18, unique=True, validators=[validar_curp]) #Columna del CURP
    rfc = models.CharField(max_length=13, unique=True, validators=[validar_rfc]) #Columna del RFC
    fecha_alta = models.DateField() #Columna de fecha de alta
    fecha_baja = models.DateField(null=True, blank=True) #Columna de fecha de baja
    salario = models.DecimalField(max_digits=10, decimal_places=2) #Columna del salario
    registro_patronal = models.CharField(max_length=11) #Columna del registro patronal
    estado = models.CharField(max_length=10, choices=ESTADOS, default="activo") #Columna para ponder el estado de trabajo del trabajador

    #Funcion para que cada trabajador se muestre con nombre y NSS 
    def __str__(self):
        return f"{self.nombre} ({self.nss})"

    class Meta:
        verbose_name =  "Trabajador"
        verbose_name_plural = "Trabajadores"