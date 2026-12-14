# AnWinux 11

Debian 12 (bookworm, **i386**) para o **EEE PC 1002HA** (Atom N270, 1 GB de RAM), com:

- **Barra de tarefas estilo Windows 11** (tint2, flutuante, arredondada). O botao **Minecraft Launcher** fica no lado esquerdo.
- **Widgets estilo Android 16** na area de trabalho (relogio grande + status), feitos com conky.
- **Painel rapido** estilo Android (Wi-Fi, som, tela): clique no relogio ou no icone do relogio.
- **Icones estilo Minecraft** (tema `AnWinux-Craft`): pastas = bau, relogio = relogio do Minecraft, navegador = bussola, texto = livro, launcher = bloco de grama.
- **Minetest + MineClone2** como "Minecraft" que roda no hardware, e **Wine** para programas .exe leves.

## Construir a ISO
Num Debian 12 (ou Ubuntu) com internet e ~10 GB livres:

    sudo ./build.sh

A ISO aparece na pasta (`live-image-i386.hybrid.iso`). Teste antes:

    qemu-system-i386 -m 1024 -cdrom live-image-i386.hybrid.iso

Gravar no pendrive (troque sdX com cuidado):

    sudo dd if=live-image-i386.hybrid.iso of=/dev/sdX bs=4M status=progress conv=fsync

No EEE PC: F2 na BIOS para habilitar boot por USB (ou ESC para o menu de boot).
Usuario `player`, senha `live`.

## Estrutura
- `build.sh` - configura e roda o live-build
- `config/package-lists/anwinux.list.chroot` - pacotes
- `config/hooks/live/` - marca (os-release), download do MineClone2, cache de icones
- `config/includes.chroot/` - arquivos que vao para o sistema (tint2, conky, tema, scripts)
- `tools/gen_assets.py` - gera icones SVG pixel-art e o papel de parede

## O que NAO e real (limites do hardware/licenca)
- Nao e Android 16 nem Windows 11: e o **visual** deles sobre Debian. Apps Android nao rodam (32 bits, sem Waydroid).
- O "Minecraft Launcher" abre o **Minetest/MineClone2**, nao o Minecraft oficial (Java Edition atual exige 64 bits e OpenGL 3.2; a GMA 950 nao tem).
- Plymouth e tema do GRUB/isolinux proprios nao estao incluidos.

## Problemas comuns
- `minetest` do Debian 12 e a 5.6. Se o MineClone2 mais recente reclamar da versao, edite `0200-minecraft-like.hook.chroot` e use `git clone --branch <tag-antigo>`.
- Se `--debian-installer live` falhar no build, remova essa linha do `build.sh` (a ISO ainda funciona como live).
- Se o widget de bateria ficar vazio, confira o nome em `ls /sys/class/power_supply/` e troque `BAT0` nos arquivos do conky.
- Picom lento? Remova a linha do picom em `~/.config/openbox/autostart` (a barra fica sem transparencia).

## Construir na nuvem (sem Linux)
1. Crie um repositorio no GitHub e envie o conteudo desta pasta (inclusive `.github/`).
2. Aba **Actions** > **Build AnWinux 11 ISO** > **Run workflow**.
3. Ao terminar (20-40 min), baixe a ISO em **Artifacts** > `AnWinux-11-iso`.
