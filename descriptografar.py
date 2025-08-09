import os
import pyaes

#Abre arquivo criptografado
nome_arquivo = input('Digite o nome do arquivo a ser descriptografado (ex: teste.txt.ransomware): ')
arquivo = open(nome_arquivo, 'rb')
dados_arquivo = arquivo.read()
arquivo.close()

#Chave descriptografia
chave = b'testeransomware0'
aes = pyaes.AESModeOfOperationCTR(chave)
dados_descriptografados = aes.decrypt(dados_arquivo)

#Remove arquivo criptografado
os.remove(nome_arquivo)

#Cria arquivo descriptografado
novo_arquivo = 'arquivo_descriptografado.txt'
novo_arquivo = open(f'{novo_arquivo}', 'wb')
novo_arquivo.write(dados_descriptografados)
novo_arquivo.close()

