from django.contrib import admin
from django.urls import path
from app.views import (
    IndexView, PessoasView, OcupacoesView, InstituicoesView, AreasView,
    CursosView, TurnosView, DisciplinasView, MatriculasView, AvaliacoesView,
    FrequenciasView, TurmasView, CidadesView, OcorrenciasView,
    CursoDisciplinasView, TiposAvaliacaoView, NotasView, EstudantesView,
    ServidoresView, UFsView, TurmaEstudantesView, EstudanteDisciplinasView
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", IndexView.as_view(), name="index"),
    path("pessoas/", PessoasView.as_view(), name="pessoas"),
    path("ocupacoes/", OcupacoesView.as_view(), name="ocupacoes"),
    path("instituicoes/", InstituicoesView.as_view(), name="instituicoes"),
    path("areas/", AreasView.as_view(), name="areas"),
    path("cursos/", CursosView.as_view(), name="cursos"),
    path("turnos/", TurnosView.as_view(), name="turnos"),
    path("disciplinas/", DisciplinasView.as_view(), name="disciplinas"),
    path("matriculas/", MatriculasView.as_view(), name="matriculas"),
    path("avaliacoes/", AvaliacoesView.as_view(), name="avaliacoes"),
    path("frequencias/", FrequenciasView.as_view(), name="frequencias"),
    path("turmas/", TurmasView.as_view(), name="turmas"),
    path("cidades/", CidadesView.as_view(), name="cidades"),
    path("ocorrencias/", OcorrenciasView.as_view(), name="ocorrencias"),
    path("curso-disciplinas/", CursoDisciplinasView.as_view(), name="curso_disciplinas"),
    path("tipos-avaliacao/", TiposAvaliacaoView.as_view(), name="tipos_avaliacao"),
    path("notas/", NotasView.as_view(), name="notas"),
    path("estudantes/", EstudantesView.as_view(), name="estudantes"),
    path("servidores/", ServidoresView.as_view(), name="servidores"),
    path("ufs/", UFsView.as_view(), name="ufs"),
    path("turma-estudantes/", TurmaEstudantesView.as_view(), name="turma_estudantes"),
    path("estudante-disciplinas/", EstudanteDisciplinasView.as_view(), name="estudante_disciplinas"),
]
