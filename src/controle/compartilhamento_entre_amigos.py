from entidades.amigo import get_amigos, set_amigos
from entidades.programa import get_programas, set_programas
from entidades.programação import get_programações, set_programações
from interfaces.interface_textual import loop_opções_execução
from útil.persistência_arquivo import carregar_arquivo, salvar_arquivo


nome_arquivo = 'compartilhamento_entre_amigos'

def salvar_aplicação():
     compartilhamento_entre_amigos = []
     compartilhamento_entre_amigos.append(get_amigos())
     compartilhamento_entre_amigos.append(get_programas())
     compartilhamento_entre_amigos.append(get_programações())
     salvar_arquivo(nome_arquivo, objetos=compartilhamento_entre_amigos)

def recuperar_aplicação():
    compartilhamento_entre_amigos = []
    try:
        with open('../../dados/' + nome_arquivo + '.csv', 'r') as arquivo:
            reader = csv.reader(arquivo)
            for linha in reader:
                compartilhamento_entre_amigos.append(linha)
        if compartilhamento_entre_amigos:
            set_amigos(compartilhamento_entre_amigos[0])
            set_programas(compartilhamento_entre_amigos[1])
            set_programações(compartilhamento_entre_amigos[2])
    except FileNotFoundError:
     compartilhamento_entre_amigos = carregar_arquivo(nome_arquivo)
     if compartilhamento_entre_amigos != None:
         set_amigos(compartilhamento_entre_amigos[0])
         set_programas(compartilhamento_entre_amigos[1])
         set_programações(compartilhamento_entre_amigos[2])

if __name__ == '__main__':
     recuperar_aplicação()
     loop_opções_execução()
     salvar_aplicação()