class Endereço:
    def __init__(self, logradouro, número, complemento, bairro, cidade, cep):
        self.logradouro = logradouro
        self.número = número
        self.complemento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.cep = cep

    def __str__(self):
        endereço_str = ' - logradouro: ' + self.logradouro + ' - número: ' + str(self.número)
        if self.complemento != None: endereço_str += ' - complemento: ' + self.complemento
        endereço_str += ' - bairro: ' + self.bairro + '\n - cidade: '  + self.cidade + ' - CEP: ' + self.cep
        return endereço_str