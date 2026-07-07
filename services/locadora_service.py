from models.filme import Filme
import json

class LocadoraService:

    def __init__(self):
      self.filmes = []

#region CRUD

    #create/adicionar
    def adicionar_filme(self, filme):

        if not isinstance(filme, Filme):
            raise TypeError("modelo de filme incorreto! ")
        
        self.filmes.append(filme)

    #read    
    def listar_filmes(self):

        if not self.filmes:
            print("Nenhum filme cadastrado.")
            return

        for  filme in self.filmes:
            
            filme.exibir_dados()
  
    def buscar_por_id(self, id):
        for filme in self.filmes:
            if filme.id == id:
               return filme
        
        return None

    def buscar_por_titulo(self, titulo):
        for filme in self.filmes:
            if titulo.lower() == filme.titulo.lower():
                return filme
         

        return None            

    #upgrade
    def editar_titulo(self, id, novo_titulo ):
        
        filme = self.buscar_por_id(id)
        if not filme:
             raise ValueError("Filme não encontrado.")

        if filme: filme.titulo = novo_titulo

    def editar_ano(self, id, novo_ano):
        
        filme= self.buscar_por_id(id)
        if not filme:
            raise ValueError("Filme não encontrado.")
        if filme: filme.ano = novo_ano

    def editar_genero(self, id, novo_genero):

        filme= self.buscar_por_id(id)
        if not filme:
            raise ValueError("Filme não encontrado.")
        if filme: filme.genero = novo_genero
        
    #delete
    def remover_filme(self, id):
        filme = self.buscar_por_id(id)

        if not filme:
            return "Filme não encontrado."

        if filme: self.filmes.remove(filme)

#endregion
   
    def alugar_filme(self, id):

        filme = self.buscar_por_id(id)

        if not filme:
            return "Filme não encontrado."

        if filme:
            if filme.disponivel:
                filme.disponivel = False

            else: return"filme indisponível no momento"

    def devolver_filme(self, id):
        
        filme = self.buscar_por_id(id)

        if not filme:
            return "Filme não encontrado."

        if filme:
            if not filme.disponivel:
                filme.disponivel = True

            else: return"não foi possivel devolver este filme pois ele ja estava disponivel"

#region Relatórios

    def filmes_disponiveis(self):
        disponiveis = []
        for filme in self.filmes:
            if filme.disponivel:
                disponiveis.append(filme)
        if not disponiveis:
            return"no momento não temos filmes disponíveis"        

        return disponiveis

    def filmes_alugados(self):
        alugados = []
        
        for filme in self.filmes:
            if not filme.disponivel:
                alugados.append(filme)

        if not alugados:
            return"no momento não temos filmes alugados"        

        return alugados  

    def filme_mais_antigo(self):
        
        if not self.filmes:
            return"locadora vazia"

        mais_antigo = self.filmes[0]
        for filme in self.filmes:
           if filme.ano < mais_antigo.ano:
               mais_antigo = filme
        return mais_antigo


    def filme_mais_novo(self):
        if not self.filmes:
            return"locadora vazia"
        
        mais_novo = self.filmes[0]
        for filme in self.filmes:
            if filme.ano > mais_novo.ano :
                mais_novo = filme
        return mais_novo

    def quantidade_filmes(self):
        return len(self.filmes)
#endregion

    def salvar_json(self):
        
        lista_dicionarios = []
        
        for filme in self.filmes:
            lista_dicionarios.append(filme.to_dict())
            
        with open("filmes.json", "w") as arquivo:
            json.dump(
                lista_dicionarios, 
                arquivo,
                indent=4,
                ensure_ascii=False,
                encoding="utf-8"
            )
            
    def carregar_json(self):
        self.filmes.clear()
        try:
            with open("filmes.json", "r", encoding="utf-8") as arquivo:
                lista_dicionarios = json.load(arquivo)
                
            for dicionario in lista_dicionarios:
                filme = Filme.from_dict(dicionario)
                self.filmes.append(filme)   
                    
        except FileNotFoundError:
            print("Arquivo não encontrado. Nenhum filme carregado.")        
