import json
import os

ARQUIVO_DADOS = 'biblioteca.json'
biblioteca = {}
proximo_id = 1

def carregar_dados():
    global biblioteca, proximo_id
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
                dados = json.load(f)
                biblioteca = dados.get('livros', {})
                proximo_id = dados.get('proximo_id', 1)
                print("Dados carregados com sucesso!")
        except json.JSONDecodeError:
            print("Erro ao decodificar JSON. Iniciando biblioteca vazia.")
            biblioteca = {}
            proximo_id = 1
        except Exception as e:
            print(f"Erro ao carregar dados: {e}. Iniciando biblioteca vazia.")
            biblioteca = {}
            proximo_id = 1
    else:
        print("Arquivo de dados não encontrado. Iniciando biblioteca vazia.")

def salvar_dados():
    try:
        with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
            json.dump({'livros': biblioteca, 'proximo_id': proximo_id}, f, indent=4, ensure_ascii=False)
        print("Dados salvos com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar dados: {e}")

def cadastrar_livro():
    global proximo_id
    titulo = input("Digite o título do livro: ").strip()
    autor = input("Digite o autor do livro: ").strip()

    if not titulo or not autor:
        print("Título e autor não podem ser vazios.")
        return

    biblioteca[str(proximo_id)] = {'titulo': titulo, 'autor': autor}
    print(f"Livro '{titulo}' cadastrado com o ID {proximo_id}.")
    proximo_id += 1
    salvar_dados()

def listar_livros():
    if not biblioteca:
        print("A biblioteca está vazia.")
        return

    print("\n--- Livros na Biblioteca ---")
    for id_livro, dados_livro in biblioteca.items():
        print(f"ID: {id_livro} | Título: {dados_livro['titulo']} | Autor: {dados_livro['autor']}")
    print("---------------------------\n")

def buscar_livro_por_titulo():
    termo_busca = input("Digite o título (ou parte dele) para buscar: ").strip().lower()
    encontrados = False
    print("\n--- Resultados da Busca ---")
    for id_livro, dados_livro in biblioteca.items():
        if termo_busca in dados_livro['titulo'].lower():
            print(f"ID: {id_livro} | Título: {dados_livro['titulo']} | Autor: {dados_livro['autor']}")
            encontrados = True
    if not encontrados:
        print("Nenhum livro encontrado com este título.")
    print("---------------------------\n")

def remover_livro():
    id_remover = input("Digite o ID do livro a ser removido: ").strip()
    if id_remover in biblioteca:
        livro_removido = biblioteca.pop(id_remover)
        print(f"Livro '{livro_removido['titulo']}' (ID: {id_remover}) removido com sucesso.")
        salvar_dados()
    else:
        print("ID de livro não encontrado.")

def atualizar_livro():
    id_atualizar = input("Digite o ID do livro a ser atualizado: ").strip()
    if id_atualizar in biblioteca:
        print(f"Atualizando livro (ID: {id_atualizar}): {biblioteca[id_atualizar]['titulo']} por {biblioteca[id_atualizar]['autor']}")
        novo_titulo = input("Digite o novo título (deixe em branco para manter): ").strip()
        novo_autor = input("Digite o novo autor (deixe em branco para manter): ").strip()

        if novo_titulo:
            biblioteca[id_atualizar]['titulo'] = novo_titulo
        if novo_autor:
            biblioteca[id_atualizar]['autor'] = novo_autor
        
        print("Livro atualizado com sucesso!")
        salvar_dados()
    else:
        print("ID de livro não encontrado.")

def exibir_menu():
    print("\n--- Gerenciador de Biblioteca ---")
    print("1 - Cadastrar novo livro")
    print("2 - Listar todos os livros")
    print("3 - Buscar livro por título")
    print("4 - Remover livro por ID")
    print("5 - Atualizar informações de livro")
    print("0 - Sair")
    print("---------------------------------")

def main():
    carregar_dados()
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == '1':
            cadastrar_livro()
        elif opcao == '2':
            listar_livros()
        elif opcao == '3':
            buscar_livro_por_titulo()
        elif opcao == '4':
            remover_livro()
        elif opcao == '5':
            atualizar_livro()
        elif opcao == '0':
            print("Saindo do programa. Até mais!")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")

if __name__ == "__main__":
    main()