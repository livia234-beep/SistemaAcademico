
from datetime import date
from app.models import (
    UF, Cidade, Ocupacao, Pessoa, Estudante, Servidor,
    Instituicao, AreaSaber, Curso, Turno, Disciplina,
    CursoDisciplina, Matricula, TipoAvaliacao, Avaliacao,
    NotaAvaliacao, Frequencia, Turma, TurmaEstudante,
    Ocorrencia, EstudanteDisciplina
)


# UFs
ufs = []
for nome, sigla in [
    ("Minas Gerais", "MG"),
    ("Sao Paulo", "SP"),
    ("Rio de Janeiro", "RJ"),
    ("Parana", "PR"),
    ("Bahia", "BA")
]:
    obj, _ = UF.objects.get_or_create(sigla=sigla, defaults={"nome": nome})
    ufs.append(obj)


# Cidades
cidades = []
for i, nome in enumerate([
    "Muzambinho", "Campinas", "Niteroi", "Curitiba", "Salvador"
]):
    obj, _ = Cidade.objects.get_or_create(
        nome=nome, uf=ufs[i]
    )
    cidades.append(obj)


# Ocupacoes
ocupacoes = []
for nome in [
    "Estudante", "Professor", "Secretario",
    "Coordenador", "Diretor"
]:
    obj, _ = Ocupacao.objects.get_or_create(nome=nome)
    ocupacoes.append(obj)


# Pessoas
for i in range(5):
    Pessoa.objects.get_or_create(
        cpf=f"1000000000{i}",
        defaults={
            "nome": f"Pessoa Comum {i + 1}",
            "nome_do_pai": f"Pai {i + 1}",
            "nome_da_mae": f"Mae {i + 1}",
            "data_nasc": date(2000, i + 1, 10),
            "email": f"pessoa{i + 1}@teste.com",
            "cidade": cidades[i],
            "ocupacao": ocupacoes[i]
        }
    )


# Estudantes
estudantes = []
for i in range(5):
    obj, _ = Estudante.objects.get_or_create(
        matricula_academica=f"202600{i + 1}",
        defaults={
            "nome": f"Estudante {i + 1}",
            "nome_do_pai": f"Pai Estudante {i + 1}",
            "nome_da_mae": f"Mae Estudante {i + 1}",
            "cpf": f"2000000000{i}",
            "data_nasc": date(2005, i + 1, 10),
            "email": f"estudante{i + 1}@teste.com",
            "cidade": cidades[i],
            "ocupacao": ocupacoes[0]
        }
    )
    estudantes.append(obj)


# Servidores
for i in range(5):
    Servidor.objects.get_or_create(
        siape=f"30000{i + 1}",
        defaults={
            "nome": f"Servidor {i + 1}",
            "nome_do_pai": f"Pai Servidor {i + 1}",
            "nome_da_mae": f"Mae Servidor {i + 1}",
            "cpf": f"3000000000{i}",
            "data_nasc": date(1980, i + 1, 10),
            "email": f"servidor{i + 1}@teste.com",
            "cidade": cidades[i],
            "ocupacao": ocupacoes[1]
        }
    )


# Instituicoes
instituicoes = []
for i in range(5):
    obj, _ = Instituicao.objects.get_or_create(
        nome=f"Instituicao {i + 1}",
        defaults={
            "site": f"https://instituicao{i + 1}.com.br",
            "email": f"contato{i + 1}@instituicao.com.br",
            "telefone": f"(35) 3000-000{i + 1}",
            "cidade": cidades[i]
        }
    )
    instituicoes.append(obj)


# Areas do saber
areas = []
for nome in [
    "Ciencias Exatas", "Ciencias Humanas",
    "Ciencias Biologicas", "Engenharias",
    "Ciencias Sociais"
]:
    obj, _ = AreaSaber.objects.get_or_create(nome=nome)
    areas.append(obj)


# Turnos
turnos = []
for nome in [
    "Matutino", "Vespertino", "Noturno",
    "Integral", "EAD"
]:
    obj, _ = Turno.objects.get_or_create(nome=nome)
    turnos.append(obj)


# Cursos
cursos = []
for i in range(5):
    obj, _ = Curso.objects.get_or_create(
        nome=f"Curso {i + 1}",
        defaults={
            "carga_horaria_total": 2400 + i * 200,
            "duracao_meses": 24 + i * 6,
            "area_saber": areas[i],
            "instituicao": instituicoes[i]
        }
    )
    cursos.append(obj)


# Disciplinas
disciplinas = []
for i, nome in enumerate([
    "Programacao", "Matematica", "Banco de Dados",
    "Engenharia de Software", "Redes de Computadores"
]):
    obj, _ = Disciplina.objects.get_or_create(
        nome=nome,
        defaults={"area_saber": areas[i]}
    )
    disciplinas.append(obj)


# Disciplinas por curso
curso_disciplinas = []
for i in range(5):
    obj, _ = CursoDisciplina.objects.get_or_create(
        curso=cursos[i],
        disciplina=disciplinas[i],
        turno=turnos[i],
        defaults={"carga_horaria": 60 + i * 10}
    )
    curso_disciplinas.append(obj)


# Tipos de avaliacao
tipos = []
for nome in [
    "Prova", "Projeto", "Lista de exercicios",
    "Trabalho", "Seminario"
]:
    obj, _ = TipoAvaliacao.objects.get_or_create(nome=nome)
    tipos.append(obj)


# Avaliacoes
avaliacoes = []
for i in range(5):
    obj, _ = Avaliacao.objects.get_or_create(
        descricao=f"Avaliacao {i + 1}",
        curso=cursos[i],
        disciplina=disciplinas[i],
        defaults={
            "nota": 10,
            "tipoavaliacao": tipos[i]
        }
    )
    avaliacoes.append(obj)


# Notas das avaliacoes
for i in range(5):
    NotaAvaliacao.objects.get_or_create(
        estudante=estudantes[i],
        avaliacao=avaliacoes[i],
        defaults={"nota": 7 + i * 0.5}
    )


# Frequencias
for i in range(5):
    Frequencia.objects.get_or_create(
        curso=cursos[i],
        disciplina=disciplinas[i],
        pessoa=estudantes[i],
        defaults={"numero_faltas": i}
    )


# Turmas
turmas = []
for i in range(5):
    obj, _ = Turma.objects.get_or_create(
        nome=f"Turma {i + 1}",
        defaults={"turno": turnos[i]}
    )
    turmas.append(obj)


# Estudantes nas turmas
for i in range(5):
    TurmaEstudante.objects.get_or_create(
        turma=turmas[i],
        estudante=estudantes[i]
    )


# Matriculas
for i in range(5):
    Matricula.objects.get_or_create(
        instituicao=instituicoes[i],
        curso=cursos[i],
        pessoa=estudantes[i],
        defaults={
            "data_inicio": date(2026, 2, 1),
            "data_previsao_termino": date(2028, 12, 15)
        }
    )


# Ocorrencias
for i in range(5):
    Ocorrencia.objects.get_or_create(
        descricao=f"Ocorrencia de teste {i + 1}",
        data=date(2026, 3, i + 1),
        pessoa=estudantes[i],
        defaults={
            "curso": cursos[i],
            "disciplina": disciplinas[i]
        }
    )


# Estudantes e disciplinas
for i in range(5):
    EstudanteDisciplina.objects.get_or_create(
        estudante=estudantes[i],
        disciplina=disciplinas[i],
        curso=cursos[i]
    )


print("Cadastro de dados de teste concluido!")
