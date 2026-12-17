# Organizador de Arquivos

## Problema
A pasta de downloads (ou qualquer outra) vira uma bagunça com o tempo: imagens, PDFs, áudios e vídeos misturados. Organizar tudo na mão leva tempo e é fácil esquecer de fazer.

## O que aprendi
- Usar `pathlib` para navegar em pastas e arquivos
- Dicionários e conjuntos para mapear extensões por categoria
- Funções pequenas e com responsabilidade única
- Validar a entrada do usuário antes de executar
- Mover arquivos com `shutil` de forma segura

## Como executar
1. Tenha o Python 3 instalado
2. No terminal, dentro da pasta do projeto, rode:
   ```bash
   python organizador.py
   ```
3. Digite o caminho da pasta que você quer organizar e aperte Enter

O programa cria as subpastas `imagens`, `documentos`, `audios`, `videos` e `outros` dentro da pasta escolhida e move cada arquivo para a sua categoria.
