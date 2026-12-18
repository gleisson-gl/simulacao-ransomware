from pathlib import Path
from cryptography.fernet import Fernet

BASE = Path.home() / "projeto-dio-ransomware"

PASTA_ORIGEM = BASE / "evidencias" / "arquivos_criptografados"
PASTA_RECUPERADOS = BASE / "evidencias" / "arquivos_recuperados"

chave = (BASE / "chave.key").read_bytes()
fernet = Fernet(chave)

PASTA_RECUPERADOS.mkdir(parents=True, exist_ok=True)

for arquivo in PASTA_ORIGEM.glob("*.encrypted"):
    conteudo = arquivo.read_bytes()
    recuperado = fernet.decrypt(conteudo)

    nome_original = arquivo.name.removesuffix(".encrypted")
    destino = PASTA_RECUPERADOS / nome_original

    destino.write_bytes(recuperado)

    print(f"Arquivo recuperado: {nome_original}")

print("Recuperação concluída.")
