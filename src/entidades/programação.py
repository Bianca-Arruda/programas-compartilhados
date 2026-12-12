from entidades.amigo import Amigo, get_amigos
from entidades.programa import inserir_programa, get_programas, Filme, Série, Documentário

programações = []

def get_programações(): return programações

def set_programações(programações1):
     global programações
     programações = programações1

def inserir_programação(programação):
     if programação not in programações: programações.append(programação)
     else: print('Programação já catálogada --- ' + str(programação))

def filtrar_programações(assistido_programa= None,
                         categoria_amizade_programação=None, cidade_amigo=None, estrangeiro_filme = None,
                         segmento_série = None, duração_mínima_documentário=None):
    programações_selecionadas = []
    for programação in programações:
        if assistido_programa in (True, False) and programação.programa.assistido != assistido_programa: continue
        if isinstance(programação.programa, Documentário):
            if duração_mínima_documentário != None \
                    and programação.programa.duração < duração_mínima_documentário: continue
        if isinstance(programação.programa, Filme):
            if estrangeiro_filme in (True, False) and programação.programa.estrangeiro != estrangeiro_filme: continue
        if isinstance(programação.programa, Série):
            if segmento_série != None and programação.programa.segmento != segmento_série: continue
        if categoria_amizade_programação != None and programação.categoria_amizade != categoria_amizade_programação: continue
        if cidade_amigo != None and programação.amigo.endereço.cidade != cidade_amigo: continue
        programações_selecionadas.append(programação)
    return programações_selecionadas

class Programação:

    def __init__(self, amigo, programa, categoria_amizade, data_compartilhamento):
        self.amigo = amigo
        self.programa = programa
        self.categoria_amizade = categoria_amizade if categoria_amizade in ('V.I.P', 'Tradicional', 'Convidado') else 'nenhuma'
        self.data_compartilhamento = data_compartilhamento
        self.pontos_fidelidade = -1.0

    def __str__(self):
        programação_str = 'Amigo inscrito'
        if self.amigo.sexo == 'F': programação_str = 'Amiga inscrita'
        programação_str += ':\n - ' + str(self.amigo) + '\n - Compartilhou o programa ' + str(self.programa) \
                           + '\n - Data de compartilhamento: ' + str(self.data_compartilhamento)
        if self.categoria_amizade != 'nenhuma': programação_str += " - categoria da amizade: " + self.categoria_amizade
        if self.pontos_fidelidade >= 0: programação_str += " - pontos de fidelidade: " + str(self.pontos_fidelidade)
        return programação_str


    def __str__(self):
        return 'Programação em ' + str(self.data_compartilhamento) + '\n - O amigo:' + str(self.amigo)\
               + '\n - compartilhou - ' + str(self.programa)

    def __eq__(self, Programação):
        if str(self) == str(Programação): return True
        else: return False

    def __ne__(self, programação): return not self == programação