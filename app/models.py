
from django.db import models


class UF(models.Model):
    nome = models.CharField(max_length=100)
    sigla = models.CharField(max_length=2, unique=True)

    def __str__(self):
        return self.sigla


class Cidade(models.Model):
    nome = models.CharField(max_length=100)
    uf = models.ForeignKey(UF, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.nome} - {self.uf}"


class Ocupacao(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome


class Pessoa(models.Model):
    nome = models.CharField(max_length=150)
    nome_do_pai = models.CharField(max_length=150)
    nome_da_mae = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, unique=True)
    data_nasc = models.DateField()
    email = models.EmailField()
    cidade = models.ForeignKey(
        Cidade, on_delete=models.SET_NULL, null=True, blank=True
    )
    ocupacao = models.ForeignKey(
        Ocupacao, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.nome


class Estudante(Pessoa):
    matricula_academica = models.CharField(max_length=30, unique=True)


class Servidor(Pessoa):
    siape = models.CharField(max_length=30, unique=True)


class Instituicao(models.Model):
    nome = models.CharField(max_length=150)
    site = models.URLField(blank=True)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    cidade = models.ForeignKey(
        Cidade, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.nome


class AreaSaber(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome


class Curso(models.Model):
    nome = models.CharField(max_length=150)
    carga_horaria_total = models.PositiveIntegerField()
    duracao_meses = models.PositiveIntegerField()
    area_saber = models.ForeignKey(
        AreaSaber, on_delete=models.SET_NULL, null=True, blank=True
    )
    instituicao = models.ForeignKey(
        Instituicao, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.nome


class Turno(models.Model):
    nome = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nome


class Disciplina(models.Model):
    nome = models.CharField(max_length=150)
    area_saber = models.ForeignKey(
        AreaSaber, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.nome


class CursoDisciplina(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT)
    carga_horaria = models.PositiveIntegerField()

    class Meta:
        unique_together = ('curso', 'disciplina', 'turno')

    def __str__(self):
        return f"{self.curso} - {self.disciplina}"


class Matricula(models.Model):
    instituicao = models.ForeignKey(Instituicao, on_delete=models.PROTECT)
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT)
    pessoa = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    data_inicio = models.DateField()
    data_previsao_termino = models.DateField()

    def __str__(self):
        return f"{self.pessoa} - {self.curso}"


class TipoAvaliacao(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome


class Avaliacao(models.Model):
    descricao = models.CharField(max_length=200)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    tipoavaliacao = models.ForeignKey(
        TipoAvaliacao, on_delete=models.PROTECT
    )

    def __str__(self):
        return self.descricao


class NotaAvaliacao(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    avaliacao = models.ForeignKey(Avaliacao, on_delete=models.CASCADE)
    nota = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        unique_together = ('estudante', 'avaliacao')

    def __str__(self):
        return f"{self.estudante} - {self.avaliacao}"


class Frequencia(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    numero_faltas = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.pessoa} - {self.disciplina}"


class Turma(models.Model):
    nome = models.CharField(max_length=100)
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT)

    def __str__(self):
        return self.nome


class TurmaEstudante(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('turma', 'estudante')

    def __str__(self):
        return f"{self.turma} - {self.estudante}"


class Ocorrencia(models.Model):
    descricao = models.TextField()
    data = models.DateField()
    curso = models.ForeignKey(
        Curso, on_delete=models.SET_NULL, null=True, blank=True
    )
    disciplina = models.ForeignKey(
        Disciplina, on_delete=models.SET_NULL, null=True, blank=True
    )
    pessoa = models.ForeignKey(
        Pessoa, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.descricao


class EstudanteDisciplina(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('estudante', 'disciplina', 'curso')

    def __str__(self):
        return f"{self.estudante} - {self.disciplina}"
