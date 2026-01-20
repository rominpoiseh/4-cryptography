Gerenciador de criptografia pessoal desenvolvido em Python, utilizando Criptografia Simétrica (Fernet) para proteção de textos e arquivos sensíveis. O projeto conta com uma interface gráfica moderna e responsiva baseada em CustomTkinter.

![Interface do Programa](screenshot.png)

🚀 Funcionalidades
Criptografia de Arquivos: Bloqueia qualquer tipo de arquivo (documentos, imagens, vídeos) gerando uma extensão .enc.

Criptografia de Texto: Área dedicada para cifrar e decifrar mensagens rápidas diretamente na interface.

Gerenciamento de Chaves: Geração automática e carregamento de chave mestra (chave_mestra.key).

Interface Full HD: Design adaptável para resoluções altas, com modo escuro nativo.

Versão Portátil: Executável único que dispensa a instalação do Python no computador de destino.

🛠️ Tecnologias Utilizadas
Python 3.11+

CustomTkinter: Interface visual moderna (UI/UX).

Cryptography (Fernet): Lógica de segurança e cifragem.

PyInstaller: Empacotamento para executável .exe.

📦 Como usar o Executável
Acesse a pasta dist e execute o arquivo main_ui.exe.

Primeiro Passo: Clique em "Verificar/Gerar Chave". Isso criará o arquivo chave_mestra.key na mesma pasta.

⚠️ Atenção: Sem este arquivo, você não conseguirá recuperar seus dados. Faça backup da sua chave!

Para Arquivos: Selecione "Bloquear Arquivo", escolha o arquivo e ele será protegido.

Para Textos: Digite sua mensagem, clique em "Criptografar" e veja o resultado instantaneamente.

🛠️ Como rodar o código fonte
Caso queira modificar o projeto, siga os passos abaixo:

Instale as dependências:

Bash
pip install customtkinter cryptography
Execute o programa:

Bash
python main_ui.py
🔒 Segurança
Este projeto utiliza a implementação Fernet da biblioteca cryptography, que garante que qualquer dado criptografado não possa ser lido ou manipulado sem a chave de 128 bits correspondente. O Fernet utiliza:

AES no modo CBC.

HMAC com SHA256 para autenticação.

💡 Dicas de Manutenção (Para o desenvolvedor)
Para atualizar o executável:

PowerShell
python -m PyInstaller --noconsole --onefile --collect-all customtkinter main_ui.py
Organização de Arquivos:

main_ui.py: Gerencia a interface e eventos.

crypto_backend.py: Contém toda a lógica matemática e de sistema de arquivos.