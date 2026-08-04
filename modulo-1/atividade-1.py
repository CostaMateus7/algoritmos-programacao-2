def substituir_vogais(texto):
    resultado = ''
    for char in texto:
        if char in 'Aa':
            resultado += '!'
        elif char in 'Ee':
            resultado += '@'
        elif char in 'Ii':
            resultado += '#'
        elif char in 'Oo':
            resultado += '$'
        elif char in 'Uu':
            resultado += '%'
        else:
            resultado += char   
    return resultado


def processar_arquivo(entrada, saida):
    try:
        with open(entrada, 'r', encoding='utf-8') as arquivo_entrada:
            conteudo = arquivo_entrada.read()

        conteudo_codificado = substituir_vogais(conteudo)
        
        with open(saida, 'w', encoding='utf-8') as arquivo_saida:
            arquivo_saida.write(conteudo_codificado)
        
        print(f"Arquivo processado com sucesso! Conteúdo codificado e salvo em '{saida}'.")
    except FileNotFoundError:
        print(f"Erro: O arquivo '{entrada}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


arquivo_entrada = "musica.txt"
arquivo_saida = input("Digite o nome do arquivo de saída: ")
processar_arquivo(arquivo_entrada, arquivo_saida)