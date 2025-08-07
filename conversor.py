from PIL import Image
import os

pasta_origem = input("Por favor, cole aqui o caminho da pasta com as imagens originais e pressione Enter: ")

if not os.path.isdir(pasta_origem):
    print(f"\nERRO: O caminho '{pasta_origem}' não foi encontrado ou não é uma pasta válida.")
    input("Pressione Enter para sair.")
    exit()

OPCOES_FORMATO = {
    '1': 'jpg', '2': 'png', '3': 'gif', '4': 'bmp', '5': 'webp', '6': 'tiff'
}

print("\nEscolha o formato de destino:")
for chave, valor in OPCOES_FORMATO.items():
    print(f"[{chave}] {valor.upper()}")

while True:
    escolha_usuario = input("Digite o número da sua escolha: ")
    if escolha_usuario in OPCOES_FORMATO:
        formato_destino = OPCOES_FORMATO[escolha_usuario]
        break
    else:
        print("Opção inválida. Por favor, digite um dos números da lista.")

formato_destino_ext = '.' + formato_destino
qualidade = 95


nome_pasta_destino = f"Convertidas_{formato_destino.upper()}"
caminho_pasta_destino = os.path.join(pasta_origem, nome_pasta_destino)

if not os.path.isdir(caminho_pasta_destino):
    print(f"\nCriando pasta de destino: {caminho_pasta_destino}")
    os.makedirs(caminho_pasta_destino)

print(f"\nIniciando conversão para o formato '{formato_destino.upper()}'...")
arquivos_convertidos = 0

for nome_arquivo in os.listdir(pasta_origem):
    caminho_origem_arquivo = os.path.join(pasta_origem, nome_arquivo)
    if os.path.isfile(caminho_origem_arquivo):
        try:
            with Image.open(caminho_origem_arquivo) as imagem:
                print(f"Processando arquivo: {nome_arquivo}")
                nome_sem_extensao, _ = os.path.splitext(nome_arquivo)
                novo_nome_arquivo = nome_sem_extensao + formato_destino_ext
                caminho_destino_arquivo = os.path.join(caminho_pasta_destino, novo_nome_arquivo)
                if formato_destino in ['jpg', 'jpeg', 'bmp']:
                    if imagem.mode == 'RGBA' or imagem.mode == 'LA' or (imagem.mode == 'P' and 'transparency' in imagem.info):
                        imagem_convertida = Image.new("RGB", imagem.size, (255, 255, 255))
                        imagem_convertida.paste(imagem, mask=imagem.split()[-1])
                        imagem = imagem_convertida
                imagem.save(caminho_destino_arquivo, quality=qualidade)
                arquivos_convertidos += 1
        except Exception:
            continue

print(f"\nConversão concluída! {arquivos_convertidos} arquivos foram convertidos e salvos em:")
print(caminho_pasta_destino)
input("\nPressione Enter para sair.")