#Codigo de Prueba 

from datetime import date
from decimal import Decimal
from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db import IntegrityError 
from .models import Trabajador

#Prueba de un NSS mal escrito

class TrabajadorTest(TestCase):

    def test_nss_con_5_digitos_es_rechazado(self):
        t = Trabajador(
            nombre="Juan Pérez",
            nss="12345",
            curp="PEGJ800101HDFRNN09",
            rfc="PEGJ800101AB1",
            fecha_alta=date(2025, 1, 15),
            salario=Decimal("500.00"),
            registro_patronal="A1234567890",
        )
        with self.assertRaises(ValidationError):
            t.full_clean()

    def test_trabajador_duplicado(self):
        Trabajador.objects.create(
            nombre="Juan Pérez",
            nss="12345678903",
            curp="PEGJ800101HDFRNN09",
            rfc="PEGJ800101AB1",
            fecha_alta=date(2025, 1, 15),
            salario=Decimal("500.00"),
            registro_patronal="A1234567890",
        )
        with self.assertRaises(IntegrityError):
            Trabajador.objects.create(
                nombre="Juan Rodriguez",
                nss="12345678903",
                curp="PEGJ800101HDFRNN19",
                rfc="PEGJ800201AB1",
                fecha_alta=date(2025, 1, 16),
                salario=Decimal("500.00"),
                registro_patronal="A1234567890"
            )
