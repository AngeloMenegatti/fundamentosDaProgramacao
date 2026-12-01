#precisa criar um molde de uma pessoa -> class
#caracteristicas -> atributos -> variáveis
#acoes -> métodos -> funções
class Pessoa:
    # construtor é um método que informa o que precisa de caracteristicas
    def __init__(self, nome: str, email: str, telefone: str):
        self.nome = nome
        self.email = email
        self.telefone = telefone
    
    #metodo de apresentação da pessoa
    def apresentar(self) -> str:
        return f"Ola, meu nome é {self.nome}"

pessoa1 = Pessoa("Ana Lima","ana@email.com","(11) 99999-9999")
pessoa2 = Pessoa("Bruno Costa","bruno@email.com","(11) 88888-8888")

print(pessoa1.apresentar())
print(pessoa2.apresentar())