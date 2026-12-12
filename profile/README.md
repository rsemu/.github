# rsemu

**A multiplatform emulator in pure Rust**, built bottom-up on a generic framework.
Machines are described by config files, not hard-coded. CPUs, buses and devices are
components you compose: an 8-bit console, a Cortex-M microcontroller board and a
RISC-V Linux machine run on the same core. There is a JIT, snapshots,
record/replay and a gdb stub.

▶ **[Try it in the browser](https://rsemu.github.io/rsemu/)**

## Projects

| Repository | What it is |
|---|---|
| [**rsemu**](https://github.com/rsemu/rsemu) | The emulator: the command-line frontend and the home of the project, its docs and its issue tracker. |
| [**wltemu**](https://github.com/rsemu/wltemu) | Hardware-level emulation of cryptocurrency hardware wallets (Coldcard, Trezor, OneKey and more), running their real, published firmware on rsemu, natively and in the browser. |

## Use only what you need

rsemu is published as a set of independent crates, so an embedder can depend on
exactly the parts it needs. A build for one microcontroller board does not pull in
an x86 PC.

- **Framework:** [`rsemu-core`](https://github.com/rsemu/rsemu-core) (address spaces, clocks, scheduler, wires, snapshots, the machine-description language), [`rsemu-bus`](https://github.com/rsemu/rsemu-bus), [`rsemu-float`](https://github.com/rsemu/rsemu-float)
- **Translation:** [`rsemu-ir`](https://github.com/rsemu/rsemu-ir), [`rsemu-jit`](https://github.com/rsemu/rsemu-jit), [`rsemu-accel`](https://github.com/rsemu/rsemu-accel)
- **CPU cores:** [`arm`](https://github.com/rsemu/rsemu-cpu-arm) · [`x86`](https://github.com/rsemu/rsemu-cpu-x86) · [`riscv`](https://github.com/rsemu/rsemu-cpu-riscv) · [`m68k`](https://github.com/rsemu/rsemu-cpu-m68k) · [`mips`](https://github.com/rsemu/rsemu-cpu-mips) · [`sh4a`](https://github.com/rsemu/rsemu-cpu-sh4a) · [`xtensa`](https://github.com/rsemu/rsemu-cpu-xtensa) · [`z80`](https://github.com/rsemu/rsemu-cpu-z80) · [`sm83`](https://github.com/rsemu/rsemu-cpu-sm83) · [`mos6502`](https://github.com/rsemu/rsemu-cpu-mos6502) · [`w65c816`](https://github.com/rsemu/rsemu-cpu-w65c816) · [`spc700`](https://github.com/rsemu/rsemu-cpu-spc700)
- **Shared devices:** [`dev-platform`](https://github.com/rsemu/rsemu-dev-platform) · [`dev-storage`](https://github.com/rsemu/rsemu-dev-storage) · [`dev-display`](https://github.com/rsemu/rsemu-dev-display) · [`dev-periph`](https://github.com/rsemu/rsemu-dev-periph) · [`dev-usb`](https://github.com/rsemu/rsemu-dev-usb) · [`dev-secure`](https://github.com/rsemu/rsemu-dev-secure)
- **Machine families:** [`stm32`](https://github.com/rsemu/rsemu-dev-stm32) · [`rp2`](https://github.com/rsemu/rsemu-dev-rp2) · [`esp32`](https://github.com/rsemu/rsemu-dev-esp32) · [`k210`](https://github.com/rsemu/rsemu-dev-k210) · [`samd51`](https://github.com/rsemu/rsemu-dev-samd51) · [`nrf52`](https://github.com/rsemu/rsemu-dev-nrf52) · [`bcm2835`](https://github.com/rsemu/rsemu-dev-bcm2835) · [`rcar`](https://github.com/rsemu/rsemu-dev-rcar) · [`pc`](https://github.com/rsemu/rsemu-dev-pc) · [`amiga`](https://github.com/rsemu/rsemu-dev-amiga) · [`mac`](https://github.com/rsemu/rsemu-dev-mac) · [`apple`](https://github.com/rsemu/rsemu-dev-apple) · [`nes`](https://github.com/rsemu/rsemu-dev-nes) · [`snes`](https://github.com/rsemu/rsemu-dev-snes) · [`gb`](https://github.com/rsemu/rsemu-dev-gb) · [`sms`](https://github.com/rsemu/rsemu-dev-sms)
- **Hosting:** [`rsemu-host`](https://github.com/rsemu/rsemu-host) (window, audio, input, terminal frontends), [`rsemu-usermode`](https://github.com/rsemu/rsemu-usermode), [`rsemu-fw-pcbios`](https://github.com/rsemu/rsemu-fw-pcbios), [`rsemu-ffi`](https://github.com/rsemu/rsemu-ffi) (C ABI)

Working on several crates at once? [`rsemu-dev`](https://github.com/rsemu/rsemu-dev) builds them together from local checkouts.

## For LLMs and agents

Start at **[llms.txt](https://raw.githubusercontent.com/rsemu/rsemu/master/llms.txt)**, the index.
[llms-full.txt](https://raw.githubusercontent.com/rsemu/rsemu/master/llms-full.txt) is a single
guide with compiled examples. In brief, to embed, depend on `rsemu-core` plus the one family crate
whose board you run, with that board's `machine-*` feature:

| To | Depend on |
|---|---|
| Build machines from `.machine` text, or write devices | `rsemu-core` |
| Run a board | `rsemu-core` and its family, e.g. `rsemu-dev-nes` (`machine-nes`), `rsemu-dev-stm32` (`machine-stm32f407`) or `rsemu-dev-pc` (`machine-pc-at`) |
| Run one CPU core | `rsemu-cpu-<arch>` |
| Run a guest program with no kernel | `rsemu-usermode` and a CPU crate |
| Add gdb, a monitor, VNC, a window or PNG capture | `rsemu-host` |
| Use the C ABI | `rsemu-ffi` |
| Get every board, the CLI and the browser build | `rsemu` |

Each family registers itself into a `rsemu_core::machine::Catalog`, and
`catalog.build(name, media)` returns a machine to run. Before contributing, read
[`CLAUDE.md`](https://github.com/rsemu/rsemu/blob/master/CLAUDE.md). Never read QEMU or other
GPL emulator source.

## Principles

- **Pure Rust, few dependencies.** The library's baseline build has no dependencies at all; optional features pull in only a short, audited list. OS access is by raw syscall, and the emulation core is `no_std`.
- **Runs everywhere.** Native builds, plus WebAssembly in the browser, with and without threads.
- **Deterministic.** The same inputs give the same state hash, every run. That is what makes snapshots, record/replay and regression tests trustworthy.
- **Built from documentation.** Devices and CPUs are written from datasheets, reference manuals and ISA specifications, never from other emulators' source. Everything is MIT-licensed.

## Contributing

Issues and pull requests go to [rsemu/rsemu](https://github.com/rsemu/rsemu/issues). Read its [`CLAUDE.md`](https://github.com/rsemu/rsemu/blob/master/CLAUDE.md) design rules before writing code; the provenance rules come first.
