from django.db import models

# Create your models here.
class departamento(models.Model):
    Nome = models.CharField(max_length=20)
    Endereco = models.CharField(max_length=50)
    def __str__(self):
        return self.Nome

class projeto(models.Model):
    Nome = models.CharField(max_length=20)
    Num_dept = models.ForeignKey(departamento,on_delete=models.CASCADE)

    def __str__(self):
        return self.Nome

class func(models.Model):
    Pnome = models.CharField(max_length=25)
    Minicial = models.CharField(max_length=1,null=True,blank=True)
    Unome = models.CharField(max_length=25)
    DataNasc = models.DateField(null=True,blank=True)
    Endereco = models.CharField(max_length=50,null=True,blank=True)
    Salario = models.FloatField()
    Cpf = models.BigIntegerField()

    Sexo_Choices = [
        ('F', 'Feminino'),
        ('M', 'Masculino'),
    ]
    Sexo = models.CharField(
        max_length=1,
        choices=Sexo_Choices,
        blank=True,
        null=True,
    )

    Num_dept = models.ForeignKey(departamento,on_delete=models.CASCADE)

    Id_supervisor = models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True)

    def __str__(self):
        return self.Pnome+' '+self.Minicial+' '+self.Unome


class dependentes(models.Model):
    Nome = models.CharField(max_length=20)
    Data_nascimento = models.DateField(null=True,blank=True)
    Parentesco = models.CharField(max_length=20)
    Id_func = models.ForeignKey(func,on_delete=models.CASCADE)
    Sexo_Choices = [
        ('F', 'Feminino'),
        ('M', 'Masculino'),
    ]
    Sexo = models.CharField(
        max_length=1,
        choices=Sexo_Choices,
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.Nome
