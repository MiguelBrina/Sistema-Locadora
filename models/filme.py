from models.genero_filme import GeneroFilme

class Filme:
    
    contador_id = 0

    def __init__(self, titulo, genero: GeneroFilme, ano, disponivel):
          
          Filme.contador_id += 1
          self.id = Filme.contador_id
          
          self.titulo = titulo
          self.genero = genero
          self.ano = ano
          self.disponivel = disponivel
    @property
    def status(self):
        return "Sim" if self.disponivel else "Não"
    
    def exibir_dados(self):

        print(f"""
                ID: {self.id}
                Título: {self.titulo}
                Gênero: {self.genero.value}
                Ano: {self.ano}
                Disponível: {self.status}
                """)
    #region Getters e Setters

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not valor or len(valor) < 2:
            raise ValueError("Título inválido.")
        self._titulo = valor


    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, valor):
        if not isinstance(valor, GeneroFilme):
            raise TypeError("Gênero inválido.")
        self._genero = valor


    @property
    def ano(self):
        return self._ano

    @ano.setter
    def ano(self, valor):
        if not isinstance(valor, int):
            raise TypeError("Ano deve ser inteiro.")

        if valor < 1888:
            raise ValueError("Ano inválido.")

        self._ano = valor


    @property
    def disponivel(self):
        return self._disponivel

    @disponivel.setter
    def disponivel(self, valor):
        if not isinstance(valor, bool):
            raise TypeError("Disponível deve ser True ou False.")

        self._disponivel = valor

    #endregion

    #region Dicionario
    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero.value,
            "ano": self.ano,
            "disponivel": self.disponivel
        }

    @classmethod
    def from_dict(cls, dados):
        filme = cls(
                        dados["titulo"],
            GeneroFilme(dados["genero"]),
                        dados["ano"],
                        dados["disponivel"]
        )
        
        filme.id = dados["id"]

        if filme.id > Filme.contador_id:
            Filme.contador_id = filme.id

        return filme

    #endregion    
