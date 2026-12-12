programas = {}
def get_programas(): return programas

def set_programas(programas1):
     global programas
     programas = programas1

def inserir_programa(programa):
     id_programa = programa.id
     if id_programa not in programas.keys(): programas[id_programa] = programa
     else: print('Programa já cadastrado --- ' + str(programa))
class Programa:

    def __init__(self, título, diretor, assistido, id):
        self.título = título
        self.diretor = diretor
        self.assistido = assistido
        self.id = id

    def __str__(self):
        programa_str = self.título + ' - Diretor: ' + self.diretor \
        + '\n - ' + str(self.id)
        if self.assistido: programa_str += ' - Já assistido'
        return programa_str

class Filme(Programa):
    def __init__(self, título, diretor, assistido, id, gênero, estrangeiro):
        super().__init__(título, diretor, assistido,id)
        self.gênero = gênero if gênero in ('Aventura', 'Comédia','Fantasia', 'Drama') else 'Indefinido'
        self.estrangeiro = estrangeiro

    def __str__(self):
        return 'Filme: ' + super().__str__() \
            + ' - Gênero: ' + self.gênero \
            + self.__to_str_estrangeiro__()

    def __to_str_estrangeiro__(self):
        if self.estrangeiro == True:
            return ' - É estrangeiro'
        else:
            return ' '
class Série(Programa):
    def __init__(self, título, diretor, assistido, id, episódios, temporadas, segmento):
        super().__init__(título, diretor, assistido, id)
        self.episódios = episódios
        self.temporadas = temporadas
        self.segmento = segmento if segmento \
                                      in ('Ação', 'Aventura', 'Comédia', 'Fantasia' , 'Ficção Científica', 'Drama', 'Policial') \
            else 'Indefinido'

    def __str__(self):
        return 'Série: ' + super().__str__() \
            + ' - Segmento da Série: ' + str(self.segmento)\
            + ' - Quantidade de Episódios: ' + str(self.episódios)\
            + ' - Quantidade de Temporadas: ' + str(self.temporadas)

class Documentário(Programa):

    def __init__(self, título, diretor, assistido, id,  tema, duração, ano_lançamento):
        super().__init__(título, diretor, assistido, id)
        self.tema = tema if tema in ('Musical', 'Biográfico', 'Investigativo', 'Vida Selvagem') \
            else 'Indefinido'
        self.duração = duração
        self.ano_lançamento = ano_lançamento

    def __str__(self):
        return 'Documentário: ' + super().__str__() \
            + ' - Tema: ' + self.tema \
            + '\n - Duração: ' + str(self.duração) + ' minutos ' \
            + ' - Ano de Lançamento: ' + str(self.ano_lançamento)