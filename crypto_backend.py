# crypto.py
import tkinter as tk
from tkinter import filedialog
from cryptography.fernet import Fernet 
import base64 
import os 

def generate_key():
    """Generate a new secure Fernet key"""
    # Convert to string so it's easy to save/copy
    key = Fernet.generate_key()  # cria uma chave aleatória forte
    key_str = key.decode('utf-8')  # decode() transforma em string para facilitar salvar o arquivo
    return key_str

# abaixo as funções principais de criptografia e descriptografia

def encrypt_text(plain_text: str, key_str: str) -> str:
    """Encrypt a message using the provided Key"""
    # convert string key back to bytes
    key_bytes = key_str.encode('utf-8')
    # create the Fernet object with that key
    fernet = Fernet(key_bytes)
    # encript the message (returns bytes)
    encrypted_bytes = fernet.encrypt(plain_text.encode('utf-8'))
    # convert to nice string to show / save
    encrypted_str = encrypted_bytes.decode('utf-8')
    return encrypted_str

def decrypt_text(encrypted_str: str, key_str: str) -> str:
    """Decrypt a message using the provided Key"""
    # convert string key back to bytes
    key_bytes = key_str.encode('utf-8')
    # create the fernet object
    fernet = Fernet(key_bytes)
    # Decrypt (input must be string -> bytes)
    encrypted_bytes = encrypted_str.encode('utf-8')
    decrypted_bytes = fernet.decrypt(encrypted_bytes)
    # Back to normal text
    plain_text = decrypted_bytes.decode('utf-8')
    return plain_text

# funções de salvar e carregar a chave em arquivo

def save_key(key: str, nome_arquivo: str = "secret_key.key"):
    """Save key in a text archive"""
    with open(nome_arquivo, 'w', encoding="utf-8") as arquivo:
        arquivo.write(key)
    print(f"Chave Salva com sucesso em: {nome_arquivo}")
    print("Guarde esse arquivo em lugar seguro!")

def load_key(nome_arquivo: str = "secret_key.key") -> str | None:
    """Load Key of a archive"""
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            key = arquivo.read().strip()
        return key
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' Não encontrado!")
        return None
    except Exception as erro:
        print(f"Erro ao carregar a chave: {erro}")
        return None

# funções para criptografar e descriptografar arquivos inteiros

def encrypt_file(original_path: str, output_path: str, key_str: str):
    """Encrypt an entire file (photo, pdf, txt, anything)"""
    key_bytes = key_str.encode('utf-8')
    fernet = Fernet(key_bytes)
    
    with open(original_path, 'rb') as input_file:
        original_data = input_file.read() 
    
    encrypted_data = fernet.encrypt(original_data) 
    
    with open(output_path, 'wb') as arquivo_saida:
        arquivo_saida.write(encrypted_data)
    
    print(f"Arquivo criptografado com sucesso!")

def decrypt_file(encrypted_path: str, output_path: str, key_str: str):
    """Decrypt an encrypted file and recover the original"""
    key_bytes = key_str.encode('utf-8')
    fernet = Fernet(key_bytes)
    
    with open(encrypted_path, 'rb') as input_file:
        encrypted_data = input_file.read() 
    
    try:
        original_data = fernet.decrypt(encrypted_data)
        with open(output_path, 'wb') as arquivo_saida:
            arquivo_saida.write(original_data)
        print(f"Arquivo descriptografado com sucesso!")
    except Exception as erro:
        print(f"Erro ao descriptografar: {erro}")

def chose_file(titulo="Select a file"):
    """Open window to chose a file"""
    root = tk.Tk()
    root.withdraw() 
    root.attributes('-topmost', True) 

    open_path = filedialog.askopenfilename(
        title=titulo, 
        filetypes=[
            ("Todos os arquivos", "*.*"),
            ("Imagens", "*.jpg *.png *.jpeg *.gif"),
            ("PDF", "*.pdf"),
            ("Documentos", "*.txt *.docx *.doc"),
            ("Outros", "*.*")
        ]
    )
    
    root.destroy() 
    
    if not open_path:
        return None
        
    return open_path

# teste

def chose_file(titulo="Select a file"):
    """Open window to chose a file"""
    root = tk.Tk()
    root.withdraw() 
    root.attributes('-topmost', True) 

    open_path = filedialog.askopenfilename(
        title=titulo, 
        filetypes=[
            ("Todos os arquivos", "*.*"),
            ("Imagens", "*.jpg *.png *.jpeg *.gif"),
            ("PDF", "*.pdf"),
            ("Documentos", "*.txt *.docx *.doc")
        ]
    )
    
    root.destroy() 
    
    if not open_path:
        return None
        
    return open_path

# O ARQUIVO ACABA AQUI!

# teste

#if __name__ == "__main__":

   # minha_chave = load_key("chave_mestra.key")

   

    #if minha_chave is None:

     #   minha_chave = generate_key()

      #  save_key(minha_chave, "chave_mestra.key")



    #while True:

     #   print("\nO que você quer fazer?")

      #  print("1 - Criptografar um arquivo")

       # print("2 - Descriptografar um arquivo")

        #print("0 - Sair")

       # opcao = input("Digite 1 ou 2: ").strip()



        #if opcao == "0": break



        #elif opcao == "1":

         #   caminho_original = chose_file("Select file to encrypt")

          #  if caminho_original:

                # caminho_original já é o caminho completo (Ex: C:/Users/Docs/foto.jpg)

                # Adicionando .enc ao final, ele mantém o caminho da pasta intacto

           #     caminho_travado = caminho_original + ".enc"

            #    encrypt_file(caminho_original, caminho_travado, minha_chave)

             #   print(f"Saved at original folder: {caminho_travado}")



       # elif opcao == "2":

        #    caminho_travado = chose_file("Select file to decrypt")

         #   if caminho_travado:

                # 1. Pegamos a pasta onde o arquivo selecionado está

          #      folder_path = os.path.dirname(caminho_travado)

               

                # 2. Pegamos o nome do arquivo e tiramos o .enc

           #     file_name = os.path.basename(caminho_travado).replace(".enc", "")

               

                # 3. Montamos o caminho FINAL juntando a pasta original + o nome limpo

                # Isso impede que ele caia na pasta do código

            #    caminho_recuperado = os.path.join(folder_path, "RECOV_" + file_name)
              #  decrypt_file(caminho_travado, caminho_recuperado, minha_chave)
             #   print(f"Recovered at original folder: {caminho_recuperado}")
        #else:

         #   print("Opção inválida.")