from django.db import models

class Aluno(models.Model):
    SEXO = [('M', 'Masculino'), ('F', 'Feminino'), ('O', 'Outro')]
    CURSO = [
        ('EM', 'Ensino Médio'),
        ('EF1', 'Ensino Fundamental I'),
        ('EF2', 'Ensino Fundamental II'),
        ('TEC', 'Técnico'),
    ]
    SERIE = [(str(i), f'{i}º Ano') for i in range(1, 10)]
    TURNO = [
        ('M', 'Manhã'),
        ('T', 'Tarde'),
        ('N', 'Noite'),
        ('I', 'Integral'),
    ]
    STATUS = [('Ativo', 'Ativo'), ('Inativo', 'Inativo')]
    nome_completo = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    cpf = models.CharField(max_length=14, unique=True)
    rg = models.CharField(max_length=12, unique=True)
    sexo = models.CharField(max_length=1, choices=SEXO)
    email = models.EmailField()
    telefone = models.CharField(max_length=15)
    telefone_emergencia = models.CharField(max_length=15)
    cep = models.CharField(max_length=9)
    endereco = models.CharField(max_length=255)
    numero = models.CharField(max_length=10)
    complemento = models.CharField(max_length=100, blank=True, null=True)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    uf = models.CharField(max_length=2)
    numero_matricula = models.CharField(max_length=14, unique=True, default='')
    curso = models.CharField(max_length=3, choices=CURSO)
    serie_ano = models.CharField(max_length=2, choices=SERIE)
    turno = models.CharField(max_length=1, choices=TURNO)
    status = models.CharField(max_length=7, choices=STATUS, default='Ativo')
    observacoes = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome_completo