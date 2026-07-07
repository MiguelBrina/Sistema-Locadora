from models.filme import Filme
from models.genero_filme import GeneroFilme
from services.locadora_service import LocadoraService

# =====================================
# Criando a locadora
# =====================================

locadora = LocadoraService()

# =====================================
# Criando filmes
# =====================================

filme1 = Filme(
    "Interestelar",
    GeneroFilme.FICCAO_CIENTIFICA,
    2014,
    True
)

filme2 = Filme(
    "Batman Begins",
    GeneroFilme.ACAO,
    2005,
    True
)

filme3 = Filme(
    "Toy Story",
    GeneroFilme.ANIMACAO,
    1995,
    True
)

filme4 = Filme(
    "Titanic",
    GeneroFilme.ROMANCE,
    1997,
    True
)

# =====================================
# CREATE
# =====================================

locadora.adicionar_filme(filme1)
locadora.adicionar_filme(filme2)
locadora.adicionar_filme(filme3)
locadora.adicionar_filme(filme4)

print("\n========== LISTA DE FILMES ==========")
locadora.listar_filmes()

# =====================================
# READ
# =====================================

print("\n========== BUSCA POR ID ==========")

filme = locadora.buscar_por_id(2)

if filme:
    filme.exibir_dados()

print("\n========== BUSCA POR TÍTULO ==========")

filme = locadora.buscar_por_titulo("Titanic")

if filme:
    filme.exibir_dados()

# =====================================
# UPDATE
# =====================================

print("\n========== ALTERANDO FILME ==========")

locadora.editar_titulo(2, "Batman - O Início")
locadora.editar_ano(2, 2006)

filme = locadora.buscar_por_id(2)
filme.exibir_dados()

# =====================================
# ALUGAR
# =====================================

print("\n========== ALUGANDO ==========")

locadora.alugar_filme(1)

filme = locadora.buscar_por_id(1)
filme.exibir_dados()

# =====================================
# DEVOLVER
# =====================================

print("\n========== DEVOLVENDO ==========")

locadora.devolver_filme(1)

filme = locadora.buscar_por_id(1)
filme.exibir_dados()

# =====================================
# RELATÓRIOS
# =====================================

print("\n========== FILME MAIS ANTIGO ==========")
locadora.filme_mais_antigo().exibir_dados()

print("\n========== FILME MAIS NOVO ==========")
locadora.filme_mais_novo().exibir_dados()

print("\n========== QUANTIDADE ==========")
print(locadora.quantidade_filmes())

print("\n========== DISPONÍVEIS ==========")

for filme in locadora.filmes_disponiveis():
    filme.exibir_dados()

print("\n========== ALUGADOS ==========")

locadora.alugar_filme(3)

for filme in locadora.filmes_alugados():
    filme.exibir_dados()

# =====================================
# DELETE
# =====================================

print("\n========== REMOVENDO FILME ==========")

locadora.remover_filme(4)

locadora.listar_filmes()

# =====================================
# JSON (FAREMOS NA PRÓXIMA ETAPA)
# =====================================

# locadora.salvar_json()

# locadora.carregar_json()

# locadora.listar_filmes()