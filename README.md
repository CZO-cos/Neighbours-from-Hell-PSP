# Neighbours from Hell PSP v67 — CeZeOs

Unofficial PSP fan-port source checkpoint. Co-developer: **VPST from CeZeOs™** ([contact](https://t.me/ShadowIn_TheNight)). See [credits and notices](THIRD_PARTY_NOTICES.md) for the MIT-licensed fan-port base and third-party code.

**This repository ships source code only, not the original game or a playable release.** No commercial game graphics, recordings, soundtrack, audio, converted P44 pages, executable, disc image, save or private gameplay recording is included. The original rights holders remain the owners of their material.

## Build the PSP executable

Requirements: PSPSDK with PSP firmware 6.60 support and the PSP ports used by the Makefile (libpng, zlib, pspvram plus standard PSPSDK libraries), GNU Make and a compiler in PATH. The verified clean local build used PSP GCC 15.2.0.

```sh
export PSPDEV=/opt/pspdev
export PATH="$PSPDEV/bin:$PATH"
make -C source -j2
```

The resulting `source/EBOOT.PBP` is the locally compiled engine code, not the fully assembled playable port. The PSP executable section (DATA.PSP) of the verified source build has SHA-256:

`25d7bf55aeeb1b44470657a7baa25f4249be47946f643ae47ea6d392db13db90`

### Assemble privately using previously prepared local resources

A working copy requires your own authorized, local, previously prepared v60 game folder containing its complete runtime assets and PBP metadata, **and** your own authorized original PC game reference extracted into `gamedata/` and `gfxdata/`. A raw newly installed PC game by itself is not sufficient for this validated upgrade procedure. The old import tools are retained as historical reference; a complete fresh-from-disc asset setup has not been independently validated for this checkpoint.

Install Python 3 and Pillow (see requirements, which also list NumPy used by historical import tools). The offline assembler does not download assets:

```sh
python tools/assemble_from_local.py /path/to/private-v60-game /path/to/authorized-original-reference /path/to/new-private-v67-game
```

It validates all existing input hashes, regenerates nine required animation pages from the local original graphics, assembles the new code with the existing local PBP metadata and verifies all 2,528 required runtime files. It refuses mismatched data, overwrites and a missing local build. It does not copy saves or settings. The verified assembled EBOOT.PBP hash is `77c0ac556122a75dba45e424457663619f9572dbf57c574b0cda41021bbfaf54`.

Keep generated resources and assembled game **private**; no asset/public release is granted by the source license. Preserve a backup of your existing PSP game folder and saves before installing your locally assembled copy.

If you already have the compatible local source/data layout, native tests run with `make -C source test-native`; that requires the private gameplay IR under `build/gameplay_ir` and locally prepared `source/runtime_data/episodes`. These inputs are intentionally not shipped.

## v67 stability and gameplay

- Corrected tutorial end-of-level transition waits until player door animation is fully settled, preserving the authored 150-frame slip.
- Earlier fixes retained: source-bound object/prank animations, score caps and progression, pet alarms and scolding, truthful neighbor thoughts and localized route behavior, storage pickup, floor trap anchors, door depth, and near-object portrait/toilet reactions.
- v66 introduced authored skate travel/window reaction, source-distinct prank reactions for Suntan, Pig, BBQ and Pie, heater state, balcony bird/flock and ambient object animations.
- Third full repeat: 17/17 episodes reached real victorious results in PPSSPP by controller input; this is not 100% coverage of every alternate prank or a physical-hardware performance guarantee.

[QA notes](docs/QA-v67.md) document exact scope, builds and remaining limitations. The original PC game's compiled HAL logic is not available, and exact original route timing for every conditional path is not guaranteed.

## License

See LICENSE and THIRD_PARTY_NOTICES.md. The original game is not covered by the source code license, and this project is unaffiliated with or endorsed by its rights holders.
