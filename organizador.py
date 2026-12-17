"""Organizador de arquivos por tipo.

Varre uma pasta e move cada arquivo para uma subpasta de acordo
com a sua extensão: imagens, documentos, áudios, vídeos e outros.
"""

from pathlib import Path
import shutil

# Dicionário que liga cada categoria às extensões dela.
CATEGORIAS = {
    "imagens": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "documentos": {".pdf", ".docx", ".txt", ".md", ".xlsx", ".pptx"},
    "audios": {".mp3", ".wav", ".ogg"},
    "videos": {".mp4", ".mkv", ".mov", ".avi"},
}


def descobrir_categoria(extensao: str) -> str:
    """Retorna a categoria de uma extensão, ou 'outros' se não conhecer."""
    extensao = extensao.lower()
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    return "outros"


def organizar_pasta(caminho: Path) -> dict:
    """Move os arquivos da pasta para subpastas por categoria.

    Retorna um dicionário com quantos arquivos foram para cada categoria.
    """
    resumo = {}

    # iterdir() lista tudo que está dentro da pasta.
    for item in caminho.iterdir():
        # Ignora subpastas: só organizamos arquivos.
        if not item.is_file():
            continue

        categoria = descobrir_categoria(item.suffix)
        destino = caminho / categoria

        # Cria a subpasta se ela ainda não existir.
        destino.mkdir(exist_ok=True)

        # Move o arquivo para a subpasta da categoria dele.
        shutil.move(str(item), destino / item.name)

        # Conta quantos arquivos foram para cada categoria.
        resumo[categoria] = resumo.get(categoria, 0) + 1

    return resumo


def main() -> None:
    print("=== Organizador de arquivos ===")
    entrada = input("Digite o caminho da pasta que você quer organizar: ").strip()
    pasta = Path(entrada).expanduser()

    # Valida a entrada antes de mexer em qualquer arquivo.
    if not pasta.is_dir():
        print(f"Ops: '{pasta}' não é uma pasta válida.")
        return

    resumo = organizar_pasta(pasta)

    if not resumo:
        print("Nenhum arquivo encontrado para organizar.")
        return

    print("\nPronto! Arquivos organizados:")
    for categoria, quantidade in sorted(resumo.items()):
        print(f"  {categoria}: {quantidade} arquivo(s)")


# Só roda o programa quando o arquivo é executado diretamente.
if __name__ == "__main__":
    main()
