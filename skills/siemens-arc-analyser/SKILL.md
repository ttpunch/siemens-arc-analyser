---
name: siemens-arc-analyser
description: Use when identifying SINUMERIK ARC archives or STEP 7 projects read-only.
version: 1.5.0
license: MIT
metadata:
  hermes:
    tags: [sinumerik, cnc, arc, archive, plc, read-only, step7, s7-300, awl, fc, fb]
---

# Siemens ARC Analyser

Read-only inspection of Siemens SINUMERIK `.arc` archives **and** legacy STEP 7
Classic (V5.x) projects, including block inventory and AWL/STL recovery.
Everything here operates on a copy: no project writes, no controller connection, no
restore, no execution of extracted content.

## When to use

* Identify what an `.arc` file or an archive actually is (signature first, extension
  never trusted).
* Answer "how many FC/FB does this project have", "what does FC67 do", "which blocks
  does it call", "which signals does it touch".
* Recover instruction-level AWL/STL when no Siemens software is available.

## Where the code is

This skill folder holds only instructions. The program is installed in
`~/.claude/tools/siemens-arc-analyser` (Windows: `%USERPROFILE%\.claude\tools\siemens-arc-analyser`);
every `src/`, `docs/`, `tools/` and `tests/` path below is relative to it. Set this once per
shell call, then run the commands from any directory:

```bash
export PYTHONPATH="$HOME/.claude/tools/siemens-arc-analyser/src"
```

```powershell
$env:PYTHONPATH = "$env:USERPROFILE\.claude\tools\siemens-arc-analyser\src"
```

Always write `--out` (and `--workdir`) to a scratch folder, never into the project.

`.arc` files: `python -m arc_analyser.cli <file.arc>` recognises only generic containers
(ZIP, TAR, 7z, RAR). SINUMERIK backups that start with `@@MMCIBN` are reported as `unknown`,
and nothing can be extracted from them yet. Say so instead of guessing at the contents.

## Classification first

A `.zip`/folder containing `ombstx/`, `sdb/`, `YDBs/`, `XUTILS/`, `s7asrcom/` is a
**STEP 7 Classic project package**, not a Siemens `.arc` backup. Say so explicitly,
then use the STEP 7 readers. Verify ZIP integrity, record entries/sizes and the
SHA-256 of the analyzed copy.

## STEP 7 project inventory

```bash
python -m arc_analyser.step7.s7_project <project.zip|dir> --out out/
python -m arc_analyser.step7.s7_project <project.zip|dir> --out out/ --block FC67
python -m arc_analyser.step7.s7_project <project.zip|dir> --out out/ --report-all --blobs
```

Artifacts: `blocks.csv`, `symbols.csv`, `xref.csv`, `callgraph.csv`,
`blocks/<LABEL>.md`, optional `<LABEL>.mc5`.

Rules learned the hard way (evidence in `docs/STEP7_PROJECT_FORMAT.md`):

1. **Count blocks from `BAUSTEIN.DBF`**, never by grepping archive bytes. A regex over
   a real project over-counted 65 "FC" where the catalog held 54.
2. **Check for two copies of the project inside one archive.** Enumerate every
   `ombstx/offline/*/BAUSTEIN.DBF`; use `--folder` to isolate one.
3. **Memo entries are `ff ff` + u16 header(8) + u32 length + payload**, not
   `0x1A1A`-terminated. Bound every payload with the declared length, which equals
   `MC5LEN`/`SSBLEN`/`ADDLEN`.
4. Block titles, section titles and reference lists are ordinary memo text — read
   them before claiming logic is unavailable.
5. `TYP` codes: 8=OB, 10=DB, 12=FC, 13=SFC, 14=FB, 27=VAT, 0=UDT.
6. `XR` `OPTYPE`: 2=I, 3=Q, 4=M, 5=DB access, 12=FC call, 13=FB call; 8/9/14 are
   unresolved and must be reported raw.

7. **Projects with more than one PLC program:** the inventory reads one program at a time
   (`--folder 00000001` selects another) but merges the symbol and cross-reference tables of
   all of them, so symbol names and operand footprints can belong to the other program. For
   such projects take names from the decoded AWL, which uses each program's own symbols.

## AWL / STL recovery

Route A (symbolic) is built and ready; it needs only the installed .NET 10 runtime. Route B
(independent cross-check) needs an `mc7dis` binary that is **not built** on this machine.

```bash
python -m arc_analyser.step7.s7_dotnet_awl <project.zip|dir> --out out/ --all --workdir work/
python -m arc_analyser.step7.s7_awl       <project.zip|dir> --out out/ --awl-all   # route B
```

Each PLC program is written to its own folder, `out/<offline folder>_<program>/<LABEL>.awl`
(for example `00000002_Programme_S7_3/OB1.awl`). The number is the `ombstx/offline` folder that
the inventory shows; the console line above it names the station and CPU. Never merge these
folders: programs reuse block numbers. Use a fresh `--workdir` per ZIP, because an earlier
extraction with the same folder name is reused. Read the console output for blocks that failed
to decode: they are listed by name and have no file.

On Windows use long (not 8.3) paths and the notes in `docs/AWL_RECOVERY.md`; the wrapper
handles `dotnet.exe` and the PATH separator. Decoded AWL is symbolic and readable: start from
OB1 to get the real call order, then follow `CALL`/`UC`/`CC` lines. For explanation tasks across
TIA Portal and STEP 7 projects, see the `tiaHarness` skill.

Verify a decode against the block's stored reference list (part `00065`) and the xref
`DBNB` values before trusting it. Report a decode as a **read-only reconstruction**,
never as a Siemens-exported listing, and say it should be confirmed in SIMATIC
Manager / STEP 7 Classic before maintenance decisions.

## Safety

Never modify originals, connect to controllers, restore data, execute extracted
programs, upload archives, or expose confidential machine contents. Analyze only a
copy under a gitignored local-data directory. Reject traversal/absolute paths,
symlinks, oversized entries and decompression bombs before any extraction. Reports
must distinguish lexical evidence from unknown project semantics.

See `docs/STEP7_PROJECT_FORMAT.md`, `docs/AWL_RECOVERY.md`,
`src/arc_analyser/step7/README.md`.
