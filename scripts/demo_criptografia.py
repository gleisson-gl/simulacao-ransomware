from pathlib import Path
from cryptography.fernet import Fernet

BASE = Path.home() / "projeto-dio-ransomware"

PASTA_TESTE = BASE / "arquivos_teste"
PASTA_SAIDA = BASE / "evidencias" / "arquivos_criptografados"

chave = (BASE / "chave.key").read_bytes()
fernet = Fernet(chave)

PASTA_SAIDA.mkdir(parents=True, exist_ok=True)

for arquivo in PASTA_TESTE.glob("*.txt"):
    conteudo = arquivo.read_bytes()
    criptografado = fernet.encrypt(conteudo)

    destino = PASTA_SAIDA / f"{arquivo.name}.encrypted"
    destino.write_bytes(criptografado)

    print(f"Cópia criptografada criada: {destino.name}")

print("Demonstração concluída. Originais preservados.")
