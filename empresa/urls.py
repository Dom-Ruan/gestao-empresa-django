"""empresa URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from first_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Index.as_view(),name='index'),
    path('inserirfuncionario/',views.InserirFunc.as_view(),name='inserirfunc'),
    path('inserirdepartamento/',views.InserirDep.as_view(),name='inserirdep'),
    path('inserirprojeto/',views.InserirProj.as_view(),name='inserirproj'),
    path('inserirdependente/',views.InserirDepen.as_view(),name='inserirdepen'),
    path('atualizarfunc/',views.SelecionarFunc.as_view(),name='atualizarfunc'),
    path('atualizarfunc2/<int:pk>',views.AtualizarFunc.as_view(),name='atualizarfunc2'),
    path('atualizardep/',views.SelecionarDep.as_view(),name='atualizardep'),
    path('atualizardep2/<int:pk>',views.AtualizarDep.as_view(),name='atualizardep2'),
    path('atualizarproj/',views.SelecionarProj.as_view(),name='atualizarproj'),
    path('atualizarproj2/<int:pk>',views.AtualizarProj.as_view(),name='atualizarproj2'),
    path('deletarfunc/',views.DeletarFunc.as_view(),name='deletarfunc'),
    path('deletarfunc2/<int:pk>',views.DeletarFunc2.as_view(),name='deletarfunc2'),
    path('deletardep/',views.DeletarDep.as_view(),name='deletardep'),
    path('deletardep2/<int:pk>',views.DeletarDep2.as_view(),name='deletardep2'),
    path('deletarproj/',views.DeletarProj.as_view(),name='deletarproj'),
    path('deletarproj2/<int:pk>',views.DeletarProj2.as_view(),name='deletarproj2'),
    path('consultarfunc/',views.ConsultarFunc.as_view(),name='consultarfunc'),
    path('resultadofunc/<int:pk>',views.ResultadoFunc.as_view(),name='resultadofunc'),
    path('consultardep/',views.ConsultarDep.as_view(),name='consultardep'),
    path('resultadodep/<int:pk>',views.ResultadoDep.as_view(),name='resultadodep'),
    path('consultarproj/',views.ConsultarProj.as_view(),name='consultarproj'),
    path('resultadoproj/<int:pk>',views.ResultadoProj.as_view(),name='resultadoproj'),
]
