from pathlib import Path

pasta = Path.home() / "projeto-dio-ransomware" / "arquivos_teste"

pasta.mkdir(parents=True, exist_ok=True)

arquivos = {
    "documento.txt": "Este é um documento fictício.",
    "anotacoes.txt": "Anotações de laboratório.",
    "relatorio.txt": "Relatório de testes de segurança."
}

for nome, conteudo in arquivos.items():
    caminho = pasta / nome
    caminho.write_text(conteudo, encoding="utf-8")
    print(f"Criado: {nome}")

print("Arquivos de teste preparados.")
