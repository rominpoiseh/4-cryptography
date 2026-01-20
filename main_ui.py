import customtkinter as ctk # Importa o CustomTkinter
from tkinter import messagebox # Para mostrar avisos de sucesso ou erro
import crypto_backend as cb # Importa o seu arquivo crypto_backend.py
import os
from PIL import Image, ImageTk # Importa para manipular o GIF/Imagem

# Configuração visual
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green") 

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Janela principal
        self.title("Cofre Encrypt 1.0")
        self.after(0, lambda: self.state('zoomed'))#abre em tela cheia
        self.grid_columnconfigure(0, weight=1) #centraliza o conteúdo
        self.grid_rowconfigure(3, weight=1) #expande a caixa de texto

        # Título
        self.label = ctk.CTkLabel(self, text="Gerenciador de Criptografia", font=("Roboto", 24))
        self.label.grid(row=0, column=0, pady=30)

        # Botão: Gerar/Load
        self.bnt_key = ctk.CTkButton(self, text="Gerar Chave", command=self.acao_chave)
        self.bnt_key.grid(row=1, column=0, pady=10)

        # texto da caixinha
        self.label_text = ctk.CTkLabel(self, text="Criptografar/Descriptografar Texto:", font=("Roboto", 16))
        self.label_text.grid(row=2, column=0, pady=10) # Corrigido de row=1 para row=2

        # Entrada/saida de texto
        self.textbox_input = ctk.CTkTextbox(self, width=400, height=150, font=("Consolas", 14))
        self.textbox_input.grid(row=3, column=0, padx=50, sticky="nsew")
        self.textbox_input.insert("0.0", "Digite seu texto aqui...") 

        # Frame para botões de texto
        self.frame_text_buttons = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_text_buttons.grid(row=4, column=0, pady=20)

        # Botão: Criptografar Texto
        self.btn_encrypt_text = ctk.CTkButton(
            self.frame_text_buttons, 
            text="Criptografar Texto",
            width=300,
            height=45,
            fg_color="darkblue", 
            hover_color="#00005a",
            command=self.acao_criptografar_texto
        )
        self.btn_encrypt_text.pack(side="left", padx=10) # Use pack aqui para ficarem lado a lado dentro do frame

        # Botão: Descriptografar Texto
        self.btn_decrypt_text = ctk.CTkButton(
            self.frame_text_buttons, 
            text="Descriptografar Texto",
            width=300,
            height=45, 
            fg_color="darkred", 
            hover_color="#5a0000",
            command=self.acao_descriptografar_texto
        )
        self.btn_decrypt_text.pack(side="right", padx=10) # Use pack aqui para ficarem lado a lado
        
        # Botão: Criptografar arquivo
        self.btn_encrypt = ctk.CTkButton(
            self, text="Bloquear Arquivo (.enc)", 
            width=300, height=45, # Adicionei tamanho para combinar
            fg_color="green", hover_color="#014d01",
            command=self.acao_criptografar
        )
        self.btn_encrypt.grid(row=5, column=0, pady=10) # Corrigido row

        # Botão: Descriptografar arquivo
        self.btn_decrypt = ctk.CTkButton(
            self, text="Desbloquear Arquivo (Restaurar)", 
            width=300, height=45, # Adicionei tamanho para combinar
            fg_color="#8b0000", hover_color="#5a0000",
            command=self.acao_descriptografar
        )
        self.btn_decrypt.grid(row=6, column=0, pady=10) # Corrigido row

        # Rodapé
        self.status_label = ctk.CTkLabel(self, text="Status: Aguardando...", font=("Roboto", 12))
        self.status_label.grid(row=7, column=0, pady=30)

        # Variável para guardar a chave na RAM
        self.minha_chave = cb.load_key("chave_mestra.key")
        #mudar o ícone do programa
        try:
            self.iconbitmap("icon-crypt.ico")
        except:
            pass

    # --- Funções para Criptografia ---

    def acao_chave(self):
        self.minha_chave = cb.load_key("chave_mestra.key")
        if not self.minha_chave:
            self.minha_chave = cb.generate_key() 
            cb.save_key(self.minha_chave, "chave_mestra.key")
            messagebox.showinfo("Sucesso", "Nova chave gerada!")
        else:
            messagebox.showinfo("Chave ok", "Chave mestra carregada com sucesso.")
        self.status_label.configure(text="Status: Chave pronta para uso.")

    def acao_criptografar(self):
        if not self.minha_chave:
            messagebox.showwarning("Erro!", "Gere uma chave primeiro!")
            return
        
        caminho = cb.chose_file("Selecione o arquivo para criptografar")
        if caminho:
            saida = caminho + ".enc"
            cb.encrypt_file(caminho, saida, self.minha_chave)
            messagebox.showinfo("Concluído", f"Arquivo criptografado em:\n{saida}")
            self.status_label.configure(text=f"Status: Protegido {os.path.basename(saida)}")

    #---Criptografar e descriptografar textos ---
    def acao_criptografar_texto(self):
        if not self.minha_chave:
            messagebox.showwarning("Erro!", "Gere uma chave primeiro!")
            return
        plain_text = self.textbox_input.get("1.0", "end-1c")
        if not plain_text.strip() or plain_text == "Digite seu texto aqui...":
            messagebox.showwarning("Atenção", "Digite um texto válido para criptografar")
            return
        
        encrypted_text = cb.encrypt_text(plain_text, self.minha_chave)
        self.textbox_input.delete("1.0", "end") 
        self.textbox_input.insert("1.0", encrypted_text) 
        messagebox.showinfo("Sucesso", "Texto Criptografado com Sucesso!")
        self.status_label.configure(text="Status: Texto criptografado")

    def acao_descriptografar_texto(self):
        if not self.minha_chave:
            messagebox.showwarning("Erro!", "Gere a chave primeiro!")
            return

        encrypted_text = self.textbox_input.get("1.0", "end-1c")
        if not encrypted_text.strip():
            messagebox.showwarning("Atenção", "Digite um texto para descriptografar.")
            return

        try:
            decrypted_text = cb.decrypt_text(encrypted_text, self.minha_chave)
            self.textbox_input.delete("1.0", "end")
            self.textbox_input.insert("1.0", decrypted_text)
            messagebox.showinfo("Sucesso", "Texto descriptografado!")
            self.status_label.configure(text="Status: Texto descriptografado.")
        except Exception as e:
            messagebox.showerror("Erro", "Falha na descriptografia. Chave incorreta ou texto inválido.")
            self.status_label.configure(text="Status: Erro na descriptografia.")

    #---descriptografar arquivos---

    def acao_descriptografar(self):
        if not self.minha_chave:
            messagebox.showwarning("Erro!", "Gere uma chave primeiro!")
            return
        
        caminho_enc = cb.chose_file("Selecione o arquivo .enc")
        if caminho_enc:
            folder = os.path.dirname(caminho_enc)
            file_name = os.path.basename(caminho_enc).replace(".enc", "")
            saida = os.path.join(folder, "RESTAURADO_" + file_name)

            cb.decrypt_file(caminho_enc, saida, self.minha_chave)
            messagebox.showinfo("Concluido", f"Arquivo restaurado em:\n {saida}")
            self.status_label.configure(text=f"Status: Restaurado {file_name}")

# --- ESTA PARTE ABAIXO É O QUE INICIA O PROGRAMA ---
if __name__ == "__main__":
    app = App()
    app.mainloop()