from cryptography.fernet import Fernet
from pathlib import Path

pasta = Path.home() / "projeto-dio-ransomware"
chave = Fernet.generate_key()

arquivo = pasta / "chave.key"
arquivo.write_bytes(chave)

print("Chave de criptografia gerada com sucesso.")
