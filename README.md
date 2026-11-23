# Super Mario 3D Land no ROG Ally

Configuração de Bazzite para a recompilação Linux x86-64 de Okxmir, tag V1.1.0, commit `b664070d325c3b4a91c80f4cbd7d3ec899b8a0cb`. O jogo usa a ROM europeia fornecida pelo jogador. A cópia testada passou na verificação de código do port. O idioma instalado é inglês (`language=1`).

## Compilar e configurar

Em uma cópia limpa do projeto original na revisão indicada, aplique a correção e compile com as dependências descritas em BUILD.md. Substitua os caminhos de exemplo pelos seus. Execute o configurador com o jogo fechado.

```bash
git apply /caminho/deste-projeto/applet-eur.patch
bash build.sh --cartridge /caminho/cartucho.3ds --language en --output-directory "$HOME/Games/SuperMario3DLand-Recompiled"
python3 /caminho/deste-projeto/configurar_hd.py "$PWD" "/caminho/SM3DL 4K 1.2.0b (1080p).zip" "$HOME/Games/SuperMario3DLand-Recompiled"
install -m 755 /caminho/deste-projeto/jogar.sh "$HOME/Games/SuperMario3DLand-Recompiled/jogar.sh"
```

A correção permite consultar as informações do applet de erro europeu quando o jogo já o preparou durante a configuração inicial. O arquivo original aceitava a consulta apenas para o seletor Mii. Os sete testes do projeto passaram após essa alteração.

O configurador verifica o SHA-256 do pacote HD, usa o extrator do próprio port para instalar 297 PNGs e configura Vulkan, escala interna 4×, tela superior ampliada e tela cheia 16:9. A saída capturada no Ally foi de 1920×1080. O nome “1080p” identifica a edição das texturas. O port parte da altura original de 240 pixels e a escala 4× dá 960 pixels antes da composição na tela.

## Steam e operação

Adicione `jogar.sh` como atalho não Steam com a pasta do jogo como diretório inicial. O launcher inicia o executável Linux e grava o log em `logs/game.log`. Os saves ficam em `userdata/games/0004000000053f00/save`. Preserve `userdata` ao atualizar. F9 alterna entre as duas telas e a tela de jogo ampliada. Isso ajuda a acompanhar os diálogos da configuração inicial. R3 ou Tab alterna a visualização da tela de toque durante a fase.

No Ally, o atalho abriu em inglês e o jogo chegou à fase W1-1. O log confirmou Vulkan, escala 4×, texturas HD e o reconhecimento do controle. As fases posteriores e a taxa sustentada de quadros ficaram fora desse teste. Para reverter apenas a correção do applet, use uma cópia limpa da mesma tag, recompile e troque o executável com o jogo fechado.

[Projeto original](https://github.com/Okxmir/super-mario-3d-land-recompiled/tree/V1.1.0) · [Guia do pacote de texturas](https://github.com/TexturesGuide/SM3DL_4K_SetupGuide/wiki/Setup-Guide-&-F.A.Q)
