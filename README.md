# Retro Port Index

**[Browse 102 retro game ports](https://t3chnaztea.github.io/retro-port-index/)** · [Suggest a port](https://github.com/t3chnaztea/retro-port-index/issues/new?title=Missing+port%3A+) · [Report a hardware test](https://github.com/t3chnaztea/retro-port-index/issues/new?title=Hardware+test%3A+) · [Download the catalog](ports.json)

When I tested Mario Kart Arcade GP 2 on my GameCube, Clean Boot sent me right back to Swiss. I turned off **Prefer Clean Boot**, set **Disable Hypervisor** to **Yes** and got into a race.

That's the kind of detail I want to find when I look up a game port.

I put together this directory of fan ports, source ports and homebrew for **100 games**. You can look up a game by title, system, loader or filename. Each entry links to the people who made the port and tells you which files you need from your own copy.

## Browse by system

| System | Ports | A few games to try |
| :--- | ---: | :--- |
| [Sega Saturn](https://t3chnaztea.github.io/retro-port-index/saturn.html) | 3 | Sonic CD, Snatcher, Night Trap |
| [Nintendo GameCube](https://t3chnaztea.github.io/retro-port-index/gamecube.html) | 3 | Mario Kart Arcade GP 2, Cannon Fodder, Quake |
| [PSP](https://t3chnaztea.github.io/retro-port-index/psp.html) | 4 | Jet Grind Radio, Mario Kart 64, Quake III Arena |
| [PS Vita](https://t3chnaztea.github.io/retro-port-index/vita.html) | 10 | GTA: San Andreas, Max Payne, Half-Life |
| [Nintendo 3DS](https://t3chnaztea.github.io/retro-port-index/3ds.html) | 9 | Tyrian, Rick Dangerous, SuperTux |
| [Wii U](https://t3chnaztea.github.io/retro-port-index/wii-u.html) | 3 | Sonic CD, Sonic Mania, Doom |
| [Nintendo Switch](https://t3chnaztea.github.io/retro-port-index/switch.html) | 5 | Perfect Dark, Blood, Unreal |
| [PC and Mac](https://t3chnaztea.github.io/retro-port-index/desktop.html) | 13 | Ocarina of Time, Star Fox 64, LEGO Island |
| [PortMaster on Linux handhelds](https://t3chnaztea.github.io/retro-port-index/portmaster.html) | 52 | Fallout, Diablo, OutRun, Morrowind |

## Which copy do I need?

[Search for Sonic CD](https://t3chnaztea.github.io/retro-port-index/#q=Sonic+CD) and you'll find two ports. My Saturn patcher uses the Japanese and US Sega CD discs plus the US BIOS. [Clownacy's Wii U port](https://github.com/Clownacy/Sonic-CD-11-Decompilation-Wii-U/releases/tag/wiiu-v1.0) uses `Data.rsdk` from the 2011 remaster. Owning one edition doesn't get you both.

If you just want something to play tonight, [these 21 PortMaster packages](https://t3chnaztea.github.io/retro-port-index/#ready=1) include playable data. Some include a demo or shareware episode. Check your handheld and firmware on the linked PortMaster page.

## Does it run on real hardware?

[Three entries have console reports](https://t3chnaztea.github.io/retro-port-index/#proof=Console). Snatcher has an emulator report. The other 98 have setup notes. I haven't tested every game here.

I keep the build number next to the result. A player [finished Sonic CD v0.085 on a Japanese Saturn](https://github.com/t3chnaztea/sonic-cd-saturn/issues/5) and found a bug that cost them Time Stones. The next build includes a fix. I'd love to hear from someone who's tried that section again on v0.086.

[How I rate the evidence](https://t3chnaztea.github.io/retro-port-index/evidence.html) explains what a test proves. Two people who reproduce the same crash can give us excellent evidence of a broken build.

## Add a port or correct an entry

[Open an issue](https://github.com/t3chnaztea/retro-port-index/issues/new) with the game, target system and a link to the author's project. If you tried it, include the build, game edition, console or emulator, loader, settings and the last thing you saw. A failed boot is worth reporting.

Please leave out ROMs, disc images, BIOS files and keys. This repo hosts the index and its source code. Get each port from its author.

## Data and credits

I made the Saturn ports of Sonic CD, Snatcher and Night Trap, plus Mario Kart Arcade GP 2 for GameCube. I used AI tools to help build those projects and this index. The other 98 entries come from community projects. [PortMaster](https://portmaster.games/) supplies the handheld package details and porter credits. Each card links to its source.

To edit the catalog, change [ports.json](ports.json) and run `python3 build.py` with Python 3.10 or newer. The script generates the home page, nine system pages, the [evidence guide](evidence.inc) and [sitemap](sitemap.xml). [filter.js](filter.js) handles search. The pages also work without JavaScript.

I last checked the sources on December 17, 2026.
