amigos = {}

def get_amigos(): return amigos

def set_amigos(amigos1):
     global amigos
     amigos = amigos1

def inserir_amigo(amigo):
     cpf_amigo = amigo.cpf
     if cpf_amigo not in amigos.keys(): amigos[cpf_amigo] = amigo
     else: print('Amigo já inscrito --- ' + str(amigo))

class Amigo:

     def __init__(self, nome, cpf, data_nascimento, sexo, endereço):
         self.nome = nome
         self.cpf = cpf
         self.data_nascimento = data_nascimento
         self.sexo = sexo if sexo in ('Masculino', 'Feminino') else 'Indefinido'
         self.endereço = endereço

     def __str__(self):
         return self.nome + ' - CPF:' + self.cpf + ' - Data de nascimento: ' \
             + str(self.data_nascimento) + ' - Sexo: ' + self.sexo \
             + '\n - Endereço: ' + str(self.endereço)