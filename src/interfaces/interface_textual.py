import string

from útil.data import str_to_data
from entidades.amigo import Amigo, inserir_amigo, get_amigos
from entidades.endereço import Endereço
from entidades.programa import Filme, Série, Documentário, inserir_programa, get_programas
from entidades.programação import Programação, filtrar_programações, inserir_programação, get_programações

def loop_opções_execução():
     print('Opções de Compartilhamento')
     sair_loop = False
     while not sair_loop:
         operação = ler_str('operação [C: Cadastrar / I: Imprimir / S: Selecionar / T: imprimir Todos / <ENTER>: Parar]',
              retornar=True)
         if operação == None: break
         elif operação in ('C', 'I'):
             opção_conteúdo = ler_str('A: Amigos / C: Catálogo de Programas / P: Programações / <ENTER>: retornar]',
                retornar=True)
             if opção_conteúdo == None: pass
             elif opção_conteúdo == 'A':
                if operação == 'C': loop_leitura_amigos()
                imprimir_objetos('Amigos cadastrados', get_amigos().values())
             elif opção_conteúdo in 'C':
                if operação == 'C': loop_leitura_programas()
                imprimir_objetos('Catálogos de Programas cadastradas', get_programas().values())
             elif opção_conteúdo == 'P':
                if operação == 'C': loop_leitura_programações()
                imprimir_objetos('Programações cadastradas', get_programações())
         elif operação == 'S': loop_seleção_programações()
         elif operação == 'T':
             imprimir_objetos('Amigos cadastrados', get_amigos().values())
             imprimir_objetos('Catálogos de Programas cadastrados', get_programas().values())
             imprimir_objetos('Programações cadastradas', get_programações())

def loop_leitura_amigos():
     sair_loop = False
     print('--- Leitura de Dados de Amigos ---')
     while not sair_loop:
         amigo = ler_amigo()
         if amigo != None: inserir_amigo(amigo)
         else: print(' - ERRO : na leitura do amigo')
         sair_loop = ler_sair_loop('cadastro de amigos')

def loop_leitura_programas():
     sair_loop = False
     print('--- Leitura de Dados de Catálogos de Programas ---')
     while not sair_loop:
         programa = ler_programa()
         if programa != None: inserir_programa(programa)
         else: print(' - ERRO : na leitura do catálogo de programas')
         sair_loop = ler_sair_loop('cadastro de catálogo de programas')

def loop_leitura_programações():
     sair_loop = False
     print('--- Leitura de Dados de Programações ---')
     while not sair_loop:
         programação = ler_programação()
         if programação != None: inserir_programação(programação)
         else: print(' - ERRO : na leitura de programação')
         sair_loop = ler_sair_loop('cadastro de programações')

def loop_seleção_programações():
     sair_loop = False
     print('--- Seleção de Programações Cadastradas ---')
     while not sair_loop:
         filtros, programações_selecionadas = selecionar_programações(get_programações())
         if filtros != None:
             imprimir_objetos('Programações selecionadas com ', programações_selecionadas, filtros)
         sair_loop = ler_sair_loop('seleção de programações')

def ler_sair_loop(loop):
     try:
         sair = input('-- sair do loop de ' + loop + ' [S]: ')
         if sair == 'S': return True
     except IOError: pass
     return False

def ler_endereço_amigo():
    logradouro = ler_str('logradouro')
    if logradouro == None: return None
    número = ler_int_positivo('número da residência')
    if número == None: return None
    complemento = ler_str('complemento')
    if complemento == None: return None
    bairro = ler_str('bairro')
    if bairro == None: return None
    cidade = ler_str('cidade')
    if cidade == None: return None
    cep = ler_str('CEP')
    if cep == None: return None
    return Endereço(logradouro, número, complemento, bairro, cidade, cep)

def ler_amigo():
     nome = ler_str('nome')
     if nome == None: return None
     cpf = ler_str('cpf')
     if cpf == None: return None
     data_nascimento = ler_data('data de nascimento')
     if data_nascimento == None: return None
     sexo = ler_sexo_amigo('sexo')
     if sexo == None: return None
     endereço = ler_endereço_amigo()
     if endereço == None: return None
     return Amigo(nome, cpf, data_nascimento, sexo, endereço)

def ler_programa():
     título = ler_str('título do programa')
     if título == None: return None
     diretor = ler_str('diretor do programa')
     if diretor == None: return None
     assistido = ler_bool('programa assistido')
     if assistido == None: return None
     id = ler_str('id do programa')
     if id == None: return None
     tipo_programa = ler_str('tipo de programa [F=Filme / S=Série / D=Documentário]')
     if tipo_programa == 'F':
         gênero = ler_gênero_filme('gênero do filme')
         if gênero == None: return None
         estrangeiro = ler_bool('o filme é estrangeiro')
         if estrangeiro == None: return None
         return Filme(título, diretor, assistido, id, gênero, estrangeiro)
     if tipo_programa == 'S':
         episódios = ler_int_positivo('episódio da série')
         if episódios == None: return None
         temporadas = ler_int_positivo('temporadas da série')
         if temporadas == None: return None
         segmento = ler_segmento_série('segmento da série')
         if segmento == None: return None
         return Série(título, diretor, assistido, id, episódios, temporadas, segmento)
     if tipo_programa == 'D':
         tema = ler_tema_documentário('tema do documentário')
         if tema == None: return None
         duração = ler_int_positivo('duração do documentário')
         if duração == None: return None
         ano_lançamento = ler_int_positivo('ano de lançamento documentário')
         if ano_lançamento == None: return None
         return Documentário(título, diretor, assistido, id,  tema, duração, ano_lançamento)
     else: return None

def ler_programação():
     cpf_amigo = ler_str('cpf do amigo')
     if cpf_amigo == None: return None
     amigo = get_amigos()[cpf_amigo]
     if amigo == None:
         print('Amigo não inscrito')
         return None
     id_programa = ler_str('id do programa')
     if id_programa == None: return None
     programa = get_programas()[id_programa]
     if programa == None:
         print('Programa não catálogado')
         return None
     categoria_amizade_programação = ler_categoria_amizade_programação('Programação - categoria da amizade')
     if categoria_amizade_programação == None: return None
     data_compartilhamento = ler_data('data de compartilhamento')
     if data_compartilhamento == None: return None
     return Programação(amigo, programa, categoria_amizade_programação, data_compartilhamento)

def ler_str(dado, filtro=False, retornar=False):
    try:
        string = input('- ' + dado + ' : ')
        if len(string) == 0 and (filtro or retornar): return None
        if len(string) > 0: return string
    except IOError:
        pass
    print('Erro na leitura do dado: ' + dado)
    return None

def ler_int_positivo(dado, filtro=False):
    try:
        string = input('- ' + dado + ' : ')
        if len(string) == 0 and filtro: return None
        int_positivo = int(string)
        if int_positivo > 0: return int_positivo
    except ValueError:
        pass
    print('Erro na leitura/conversão do inteiro positivo: ' + dado)
    return None


def ler_float_positivo(dado, filtro=False):
    try:
        string = input('- ' + dado + ' : ')
        if len(string) == 0 and filtro: return None
        float_positivo = float(input('- ' + dado + ' : '))
        if float_positivo > 0.0: return float_positivo
    except ValueError:
        pass
    print('Erro na leitura/conversão do decimal positivo: ' + dado)
    return None


def ler_bool(dado, filtro=False):
    try:
        string = input('- ' + dado + ' [S/N]: ')
        if len(string) == 0 and filtro: return None
        if string == 'S':
            return True
        elif string == 'N':
            return False
    except ValueError:
        pass
    print('Erro na leitura do booleano: ' + dado)
    return None


def ler_data(dado, filtro=False):
    try:
        string = input('- ' + dado + ' [dd/mm/aaaa]: ')
        if len(string) == 0 and filtro: return None
        data = str_to_data(string)
        if data != None: return data
    except IOError:
        pass
    print('Erro na leitura da data: ' + dado)
    return None

def ler_sexo_amigo(filtro=False):
    try:
        string \
            = input('- sexo do amigo [M=Masculino / F=Feminino]: ')
        if len(string) == 0 and filtro: return None
        if string == 'M': return 'Masculino'
        if string == 'F': return 'Feminino'
    except IOError:
        pass
    print('Erro na leitura do sexo do amigo')
    return None

def ler_gênero_filme(filtro=False):
     try:
         string\
            = input('- gênero do filme [A=Aventura / C=Comédia / D=Drama / F=Fantasia ]: ')
         if len(string) == 0 and filtro: return None
         if string == 'A': return 'Aventura'
         if string == 'C': return 'Comédia'
         if string == 'D': return 'Drama'
         if string == 'F': return 'Fantasia'
     except IOError: pass
     print('Erro na leitura do gênero do filme')
     return None

def ler_segmento_série(filtro=False):
    try:
        string \
            = input('- segmento da série [A=Ação / C=Comédia / F=Ficção Científica / P=Policial ]: ')
        if len(string) == 0 and filtro: return None
        if string == 'A': return 'Aventura'
        if string == 'C': return 'Comédia'
        if string == 'F': return 'Ficção Científica'
        if string == 'P': return 'Policial'
    except IOError:
        pass
    print('Erro na leitura do segmento da série')
    return None


def ler_tema_documentário(filtro=False):
    try:
        string \
            = input('- tema do documentário [B=Biográfico / I=Investigativo / M=Musical / V=Vida Selvagem ]: ')
        if len(string) == 0 and filtro: return None
        if string == 'B': return 'Biográfico'
        if string == 'I': return 'Investigativo'
        if string == 'M': return 'Musical'
        if string == 'V': return 'Vida Selvagem'
    except IOError:
        pass
    print('Erro na leitura do tema do documentário')
    return None

def ler_categoria_amizade_programação(filtro=False):
    try:
        string \
            = input('- Programação - Categoria da amizade [C=Convidado / T=Tradicional / V=V.I.P] : ')
        if len(string) == 0 and filtro: return None
        if string == 'C': return 'Convidado'
        if string == 'T': return 'Tradicional'
        if string == 'V': return 'V.I.P'
    except IOError:
        pass
    print('Erro na leitura da Porgramação - categoria da amizade')
    return None

def selecionar_programações(programações):
    filtros = 'Filtros:'
    assistido_programa = ler_bool(' Programa: assistido ', filtro=True)
    if assistido_programa == True:
        filtros += 'Programa: assistido - '
    elif assistido_programa == False:
        filtros += ' '
    categoria_amizade_programação = ler_categoria_amizade_programação(filtro=True)
    if categoria_amizade_programação != None: filtros += 'Programação - Categoria da amizade: '\
                                                   + categoria_amizade_programação + ' - '
    cidade_amigo = ler_str('Amigo - cidade: ', filtro=True)
    if cidade_amigo != None: filtros += ' Amigo - cidade: '\
                                        + cidade_amigo + ' - '
    estrangeiro_filme = ler_bool(' Filme estrangeiro ', filtro=True)
    if estrangeiro_filme == True:
        filtros += '\n Filme estrangeiro - '
    elif estrangeiro_filme == False:
        filtros += '\n Filme nacional - '
    segmento_série = ler_segmento_série(filtro=True)
    if segmento_série != None: filtros += 'Série - segmento: '\
                                         + segmento_série + ' - '
    duração_mínima_documentário = ler_int_positivo(' Documentário - duração mínima: ', filtro=True)
    if duração_mínima_documentário != None: filtros += ' Documentário - duração mínima: ' \
                                                       + str(duração_mínima_documentário)
    programações_selecionadas = filtrar_programações(assistido_programa, categoria_amizade_programação, cidade_amigo,
                                                     estrangeiro_filme, segmento_série, duração_mínima_documentário)
    return filtros, programações_selecionadas

def imprimir_objetos(cabeçalho, objetos, filtros=None):
    if filtros == None:
        print('\n' + cabeçalho)
    else:
        print('\n' + cabeçalho + filtros)
    for índice, objeto in enumerate(objetos): print(str(índice + 1) + ' - ' + str(objeto))