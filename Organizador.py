import os
import shutil

from tkinter import Tk
from tkinter import filedialog

root = Tk()
root.withdraw()

print('--- Abrindo o seletor de pastas... ---')

caminho = filedialog.askdirectory(title="Selecione a pasta que você deseja organizar")

if not caminho:
    print('!--- Operação cancelada. Nenhuma pasta foi selecionada ---!')
else:
    conteudo = os.listdir(caminho)
    arquivos_movidos = 0

    print("--- Iniciando a organização dos seus arquivos ---")

    try:
        for item in conteudo:
            caminho_completo = os.path.join(caminho, item)
    
            if os.path.isfile(caminho_completo):
        
                pasta_destino = ""
        
                if item.endswith(('.pdf', '.txt', '.docx', '.xlsx')):
                    pasta_destino = 'Documentos'
                elif item.endswith(('.png', '.jpeg', '.jpg')):
                    pasta_destino = 'Imagens'
                elif item.endswith(('.exe', '.lnk')):
                    pasta_destino = 'Executaveis'
                elif item.endswith(('.zip')):
                    pasta_destino = 'Compactados'
                else:
                    pasta_destino = 'Outros'
            
                if pasta_destino:
                    caminho_destino_pasta = os.path.join(caminho, pasta_destino)
            
                    if not os.path.isdir(caminho_destino_pasta):
                        print(f'Criando a pasta {pasta_destino}')
                        os.mkdir(caminho_destino_pasta)
                
                    shutil.move(caminho_completo, caminho_destino_pasta)
                    print(f"'{item}' foi movido para '{caminho_destino_pasta}'")
                    arquivos_movidos += 1
        
        if arquivos_movidos > 0:
            print("--- Organização concluída com sucesso! ---")
        else:
            print("!--- Nenhum arquivo encontrado ---!")
        
    except Exception as e:
        print(f"!--- Ocorreu um erro inesperado durante a organização: {e} ---!")
    
print('\nPressione Enter para fechar o programa...')
input()