class Livro:
    def __init__(self,titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def detalhes(self):
        status = "Disponivel" if self.disponivel else "Indisponivel"
        print(f"Título:{self.titulo} - Autor: {self.autor} - Disponivel: {status}")
    
class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livrosEmprestados = []

    def emprestarLivro(self, livro):
        if livro.disponivel:
            livro.disponivel = False
            self.livrosEmprestados.append(livro)
        else:
            print(f"Livro '{livro.titulo}' não está disponível. ")
    
    def devolverLivro(self, livro):
        if livro in self.livrosEmprestados:
            livro.disponivel = True
            self.livrosEmprestados.remove(livro)
            print(f"{self.nome} devolveu o livro '{livro.titulo}'")
        else:
            print(f"{self.nome} nao possui o livro '{livro.titulo}' emprestado")


class Biblioteca:
    def __init__(self,nome):
        self.nome = nome
        self.livros = []

    def adicionarLivro(self, livro):
        self.livros.append(livro)
        print(f"Livro '{livro.titulo}' adicionado à biblioteca {self.nome}.")

    def exibirLivrosDisponiveis(self):
        print(f"\nLivros disponíveis na biblioteca {self.nome}:")
        disponiveis = [livro for livro in self.livros if livro.disponivel]
        if disponiveis:
            for livro in disponiveis:
                livro.detalhes()
        else:
            print("Nenhum livro disponível no momento.")


biblioteca = Biblioteca("Biblioteca Central")

livro1 = Livro("A Revolução dos Bichos", "George Orwell")
livro2 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry")
livro3 = Livro("Harry Potter e a Pedra Filosofal", "J.K. Rowling")


biblioteca.adicionarLivro(livro1)
biblioteca.adicionarLivro(livro2)
biblioteca.adicionarLivro(livro3)

usuario1 = Usuario("Maria")
usuario2 = Usuario("João")

biblioteca.exibirLivrosDisponiveis()

usuario1.emprestarLivro(livro1)
usuario2.emprestarLivro(livro2)

biblioteca.exibirLivrosDisponiveis()

usuario1.devolverLivro(livro1)

biblioteca.exibirLivrosDisponiveis()