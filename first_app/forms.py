from django.forms import ModelForm
from . import models

class FuncForm(ModelForm):
    class Meta:
        model = models.func
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['Id_supervisor'].label = 'Supervisor'
        self.fields['Pnome'].label = 'Nome'
        self.fields['Pnome'].widget.attrs['placeholder'] = 'Primeiro nome do funcionário'
        self.fields['Unome'].label = 'Último nome'
        self.fields['Unome'].widget.attrs['placeholder'] = 'Digite o seu último sobrenome'
        self.fields['DataNasc'].label = 'Data de Nascimento'
        self.fields['DataNasc'].widget.attrs['placeholder'] = 'Exemplo: 1981-08-23'
        self.fields['Minicial'].label = 'Inicial do sobrenome do meio'
        self.fields['Minicial'].widget.attrs['placeholder'] = 'Letra inicial do sobrenome do meio. Exemplo: C'
        self.fields['Endereco'].label = 'Endereço'
        self.fields['Salario'].label = 'Salário'
        self.fields['Cpf'].label = 'CPF'
        self.fields['Cpf'].widget.attrs['placeholder'] = 'Digite apenas os números'
        self.fields['Num_dept'].label = 'Departamento'

class DepForm(ModelForm):
    class Meta:
        model = models.departamento
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['Nome'].widget.attrs['placeholder'] = 'Nome do Departamento'
        self.fields['Endereco'].label = 'Endereço'
        self.fields['Endereco'].widget.attrs['placeholder'] = 'Digite o endereço do departamento'

class DepenForm(ModelForm):
    class Meta:
        model = models.dependentes
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['Nome'].widget.attrs['placeholder'] = 'Nome do dependente'
        self.fields['Data_nascimento'].label = 'Data de Nascimento'
        self.fields['Data_nascimento'].widget.attrs['placeholder'] = 'Exemplo:2018-12-21'
        self.fields['Parentesco'].widget.attrs['placeholder'] = 'Digite o parentesco'
        self.fields['Id_func'].label = 'Funcionário'

class ProjForm(ModelForm):
    class Meta:
        model = models.projeto
        fields = '__all__'

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['Nome'].widget.attrs['placeholder'] = 'Nome do Projeto'
        self.fields['Num_dept'].label = 'Departamento'
