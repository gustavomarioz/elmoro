from django.db import models

# Create your models here.


opinion_choices = {
    "S": "",
    "P": "Positiva",
    "I": "Neutra",
    "N": "Negativa",
}


class Postulante(models.Model):
    idpostulante = models.AutoField(primary_key=True)
    apellidoynombre = models.CharField(
        verbose_name="Apellido y Nombre",
        max_length=255
    )
    dni = models.CharField(
        verbose_name="DNI",
        max_length=10,
        blank=True,
        null=True
    )
    domicilio = models.CharField(
        verbose_name="Domicilio",
        max_length=60,
        blank=True,
        null=True
    )
    telefono = models.CharField(
        verbose_name="Teléfono",
        max_length=15,
        blank=True,
        null=True
    )
    opinion = models.CharField(
        verbose_name="Opinión",
        default="S",
        max_length=1,
        choices=opinion_choices,
    )
    cv = models.ImageField(
        verbose_name="CV",
        blank=True,
        null=True,
        upload_to="Postulantes",
    )

    class Meta:
        verbose_name = "postulante"
        verbose_name_plural = "postulantes"
        db_table = "postulante"
        ordering = ["apellidoynombre"]

    def opinion_postulante(self):
        return opinion_choices[self.opinion]

    def __str__(self):
        return (
            "Apellido y Nombre: "
            + str(self.apellidoynombre)
            + "-"
            + "DNI: "
            + str(self.dni)
            + "-"
            + "Domicilio: "
            + str(self.domicilio)
            + "-"
            + "Telefono: "
            + str(self.telefono)
            + "-"
            + "Opinión: "
            + str(self.opinion)
        )


class Entrevista(models.Model):
    identrevista = models.AutoField(primary_key=True)
    idpostulante = models.ForeignKey(
        Postulante,
        verbose_name="Postulante",
        on_delete=models.CASCADE,
    )
    fecha = models.DateField(verbose_name="Fecha de Entrevista")
    notas = models.TextField(blank=True, null=True, verbose_name="Notas")

    class Meta:
        verbose_name = "entrevista"
        verbose_name_plural = "entrevistas"
        db_table = "entrevista"
        ordering = ["-fecha"]

    def __str__(self):
        return (
            "Postulante: "
            + (str.self.postulante.apellidoynombre)
            + "-"
            "Fecha: "
            + str(self.fecha)
            + "-"
            + "Notas: "
            + str(self.notas)
        )
