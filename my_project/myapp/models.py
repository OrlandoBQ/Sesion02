from django.db import models
from my_project.choices import EstadoEntidades

# Create your models here.
#Table 1
class GrupoArticulo(models.Model):
	grupo_id = models.UUIDField(primary_key=True)
	codigo_grupo = models.CharField(max_length=5, null=False)
	nombre_grupo = models.CharField(max_length=150, null=False)
	estado = models.IntegerField(choices=EstadoEntidades, default = EstadoEntidades.ACTIVO)

	class Meta:
		db_table = "grupos_articulos"
		ordering = ["codigo_grupo"]

#Table 2
class LineaAticulo(models.Model):
	linea_id = models.UIDField(primary_key=True)
	codigo_linea = models.CharField(max_length=1, null=False)
	grupo = models.ForeignKey(GrupoArticulo,on_delete=models.RESTRICT,null=False,related_name='grupo_linea')
	nombre_linea = models.CharField(max_length=150,null=False)
	estadp = models.IntegerField(choices=EstadoEntidades, default = EstadoEntidades.ACTIVO)

	class Meta:
		db_table = "lineas_articulos"
		ordering = ["codigo_linea"]
	