# Status

Verified locally on 2026-10-22. Initial scaffold remains a read-only container
signature inspector. No extraction or Siemens-specific decoding is implemented.

## Environment

- Windows build 10.0.26200; PowerShell 7.6.5; Git 2.46.0.windows.1.
- CPython 3.13.14, 64-bit, available as `python`; meets Python >=3.11.
  The installed `py` launcher reports no registered Python installations.
- Created `.venv` with `python -m venv --without-pip .venv`.
  No packages or software were installed. Use `PYTHONPATH=src` for local execution.
- The project declares setuptools >=68 as its build requirement and no runtime
  dependencies. Global setuptools exists; its version/build compatibility was
  not tested. Editable installation was not attempted.
- Repository contains `src/arc_analyser/cli.py`, tests, docs, and workflow prompts.
  Initial Git status was clean on main, tracking origin/main, at 6211322.
  Remote freshness was not checked; this session previously could not write
  `.git/FETCH_HEAD`.

## Installed software evidence

Registry entries identify STEP 7 V5.7 SP3, SINUMERIK Add-on for STEP 7,
TIA Portal V13/V17/V20, SINUMERIK Commissioning 4.8.4,
SinuTrain 840D sl 4.93 HF5, SINUCOM PCIN, and ProSave V20.
Access MyMachine 4.7 and AMMEditor executables exist. DriveMonitor,
NCVar Selector, and 808D/828D toolbox directories also exist; directory presence
alone does not establish their working state or version.

7-Zip 26.02 and WinRAR 7.01 are registered and their executables exist under
Program Files, although neither command is on PATH. Windows `tar` is available
(bsdtar/libarchive 3.8.9). A bundled 7z.exe also exists under SINUMERIK
Commissioning. Siemens applications were not launched, licensed operation was
not verified, and no archive conversion capability is claimed from this inventory.
No controllers were accessed.

## Verified format coverage

| Result | Evidence used | Limits |
| --- | --- | --- |
| zip-compatible | Python zipfile.is_zipfile | Container recognition, not full integrity/content validation |
| tar-compatible | ustar marker at offset 257 | Signature only; no checksum or payload validation |
| 7z-compatible | Six-byte 7z signature | Signature only; no integrity validation |
| rar-compatible | Complete RAR4 or RAR5 signature | Signature only; no integrity validation |
| unknown | None of the above | Does not imply corrupt or invalid archive |

All results report `extraction_supported: false`. Extension alone is never used
as evidence. These labels do not identify controller generation or NC/PLC/drive
content. Siemens proprietary/binary or text archives, combined commissioning
archives, and controller-specific Power Line/Solution Line/828D/ONE variants
have no dedicated identification or decoding support. A Siemens archive using
one of the generic containers can only receive that generic label.
No real archive was inspected: no sample `.arc` files were found in the project's
`local_data/` or `raw_archives/` locations. No machine data was uploaded.

## Tests and fixes

- Initial `python -m pytest -q` could not run: pytest is not installed.
- Converted the two pytest fixtures/tests to stdlib unittest and expanded coverage
  to 11 tests, requiring no third-party test dependency.
- Fixed false RAR recognition for truncated/invalid signature suffixes.
- CLI now returns exit code 2 with a concise error instead of a traceback on
  file-access failures. Added return annotations.
- Tests cover synthetic ZIP (including empty), ustar TAR, 7z and RAR signatures,
  unknown/empty input, incomplete RAR signatures, missing paths, directories,
  CLI JSON/error behavior, unchanged fixture hashes, and no extracted files.
- First unittest attempt failed on sandbox temporary-directory permissions.
  Rerunning with TEMP/TMP pointing to the permitted Windows Temp folder passed:
  **11 tests, OK**. Synthetic 7z/RAR signatures do not establish valid payloads.

Reproduce without installing packages (PowerShell, repository root):

```powershell
$env:PYTHONPATH = 'src'
# Needed in this restricted session; normal Windows shells may not need these.
$env:TEMP = 'C:\Users\bhelcnc\AppData\Local\Temp'
$env:TMP = $env:TEMP
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Recommended next steps

1. Supply an offline copy of a representative archive in gitignored `local_data/`.
   Inspect that copy read-only; keep original backups untouched. Do not commit
   raw headers, filenames, or machine-derived reports without confidentiality review.
2. Establish the exact archive variant from local evidence, then investigate
   the installed Siemens utilities' documented offline capabilities for that variant.
   Installation presence is not proof of a usable extraction API.
3. Before implementing extraction, test rejection of traversal/absolute paths,
   symlinks, oversized entries, archive bombs, and output outside an isolated folder.
4. Add variant-specific synthetic/sanitized fixtures before claiming Siemens
   support, then implement NC/PLC/drive/machine-data classification.
5. Ask before installing packages or software. Keep all work offline from CNC
   machines and do not restore archives or execute extracted programs.

## Delivery state

`git diff --check` passed. Staging the four source/test/documentation files failed
because the session cannot create `.git/index.lock` (Permission denied).
No commit was created and nothing was pushed. Commit locally after review:

```powershell
git add src/arc_analyser/cli.py tests/test_cli.py README.md docs/STATUS.md
git commit -m "Verify Windows environment and strengthen archive inspection tests"
```

## Offline ZIP metadata inspection - 2026-10-22

This entry supersedes the earlier statement that no sample was available.
Git status was initially clean. The local-data directory and ZIP/ARC extensions
were confirmed ignored; no backup or local-data report was tracked.
Exactly one archive was present directly in the designated local-data directory.
No wider filesystem search was performed.

The existing read-only inspector identified a ZIP-compatible container, and
Python zipfile successfully read its central directory. Entry metadata uses
stored and deflate compression methods; no entries advertise encryption.
Metadata-only checks found no flagged absolute/parent-traversal paths, symlinks,
duplicate or Windows case-colliding paths, or configured size/ratio concerns.
Inspection was bounded to 100,000 entries and a 64 MiB central directory;
warning thresholds were 1 GiB per entry, 10 GiB aggregate declared size, and
compression ratios over 1,000. These checks do not certify archive safety or
payload integrity, and do not verify local-header consistency or CRCs.

Filename evidence suggests possible PLC-related and NC/configuration material.
These are inferences only, not confirmed content. Drive/machine-data categories
and a specific Siemens/controller archive variant were not established.
Detailed paths, hierarchy, entry metadata, size and SHA-256 were retained only
in an ignored local report. Before/after hashes matched. No entry payload was
read or decompressed; no extraction, testzip, restore, Siemens application,
controller connection, upload, installation, staging, commit or push occurred.

The existing standard-library suite passed again: **11 tests, OK**.
Next safe step: review the confidential local inventory on this PC and agree on
an exact offline identification plan. Any payload inspection or extraction would
be a separate task requiring explicit scope; generic ZIP recognition alone does
not demonstrate Siemens archive decoding support.

## Inventory-led identification plan - 2026-10-22

The single selected ZIP copy matched the previous local SHA-256 baseline before
inventory analysis. Local-data and report ignore rules were confirmed; no tracked
backup/report risk was found. Only existing inventory metadata and installed help
were analyzed; no member payload was opened or decompressed.

No Siemens parser or verified Siemens SDK is installed in this repository.
No Siemens Codex/VS Code skill has been established. A skill is not a decoder:
actual identification requires payload evidence matched to documented syntax or
a verified offline parser, with separate approval before member reads.

Primary filename hypotheses (confidence refers to names, never confirmed content):

| Category | Confidence | Evidence and limits |
| --- | --- | --- |
| PLC | High for source/project-like names | Several PLC source/project extensions coexist; valid syntax and project schema remain unverified |
| Configuration | Medium | Structured/configuration extensions; not proof of NC machine data |
| NC | Unsupported | No category-specific hit in the conservative inventory rules; absence is not proved |
| Drive | Unsupported | No category-specific hit; absence is not proved |
| HMI | Unsupported | No category-specific hit; absence is not proved |
| Unknown | Low | Most files have database/index or other opaque extensions; no schemas decoded |

This suggests a STEP 7 project-like ZIP, not a confirmed controller archive
variant. Earlier generic NC/configuration grouping should not be interpreted as
positive NC evidence: generic configuration files are ambiguous.

Installed documentation findings:

- STEP 7 readme documents standard ZIP archive/retrieval support. Its getting-
  started manual describes Archive and Print commands. This is documentary
  evidence only, not a tested project-open or export operation.
- Installed S7-SCL manual describes ASCII sources and import/export, plus standard
  editor source creation. No exact compiled-block-to-source workflow was verified.
- Installed SinuTrain operating manual describes binary and punched-tape archives,
  recommending punched-tape for external processing. This does not identify the
  selected ZIP or supply a binary decoding schema.
- Commissioning ATW guideline was searched without finding applicable archive-
  format evidence. Add-on help candidates exist but ownership/content and archive
  capabilities were not established. Compiled help was not decoded; no utility
  or SDK API was verified. Search coverage is limited, not proof of nonexistence.

Private report contains member-level groups, documentation locations/page evidence,
confidence/reasons, and a shortlist of five nonempty small entries: likely PLC
source, structured metadata, notes, and a possibly binary project descriptor.
No payload classification has been confirmed. All details stay ignored locally.

Proposed subsequent approved inspection only: recheck hash and exact allowlist;
maximum five entries, 64 KiB decompressed per entry, 256 KiB aggregate, compression
ratio at most 100, 100,000 inventory entries, and 64 MiB central-directory metadata.
Reject links, traversal/absolute or ambiguous Windows paths, encryption, unsupported
compression, duplicate names, and size inconsistencies. Stream at most 4 KiB chunks
in a worker capped at 256 MiB and ten seconds with explicit actual-output counters;
abort on limit or integrity failure. No extraction, nested archive processing,
restore, or archive-provided filesystem paths. Generated private reports only in
a new ignored local output directory, with confinement/reparse checks. Strict text
encoding/BOM handling; binary, ambiguous encoding or unknown data stays unknown,
with no guessed schema. Escape all output and do not render active content.
No payload reader or extraction implementation was added in this run.

Tests: existing standard-library suite passed, **11 tests, OK**. No dependency
installation, network access, Siemens application launch, controller access,
staging, commit or push. Approval is required before reading any shortlisted
payload or using proprietary utilities. Exact Siemens format remains unresolved.

## Approved bounded payload classification - 2026-10-22

The prior private allowlist and unchanged archive baseline were verified before
reading. Git ignore protection for private data and reports was confirmed; no
tracked backup risk was present. Only the five previously shortlisted members
were inspected. Exact names, hashes and member-level results remain exclusively
in a new ignored local report directory. No raw member files were written.

Confirmed observations:

- Two members contain readable text with STEP 7-style block declarations, a body
  start marker, and corresponding block-end markers. Readable PLC source text
  was therefore observed, beyond filename clues. This is syntax-marker evidence,
  not full grammar/type checking, compilation, verified project compatibility,
  confirmation of controller-loaded logic, or proprietary binary decoding.
- One member is well-formed structured XML metadata with no DTD/entities; its
  configuration meaning and correctness have not been verified.
- Two members remain binary/unknown under strict supported text decoding.
  Their schemas and meanings were not guessed. No NC or drive payload content
  was established by these five reads.

Added an allowlisted in-memory reader supporting only stored/raw-deflate ZIP
members, with bounded decompressor output and CRC/actual-size checks. It rejects
unsafe or colliding paths, special/link entries, encrypted/unsupported entries,
unsupported data descriptors, mismatched headers, overlapping selected compressed
ranges, and recognizable nested archives. It does not implement extraction or
Siemens-specific parsing. Unknown nested formats cannot be identified universally;
no nested content is recursively opened.

Limits enforced: five members, 64 KiB each, 256 KiB aggregate, compression ratio
at most 100, 100,000 inventory entries, 64 MiB central-directory metadata, and
chunks/output batches at most 4 KiB. A Windows Job Object enforces 256 MiB process
and job committed-memory limits and a single-process limit; the parent enforces
a ten-second wall-clock timeout with kill/wait on expiry. Memory configuration
was queried back and a synthetic 300 MiB allocation failed under the cap. These
Windows memory limits constrain committed memory, not a sampling-based RSS check.
No additional member was read after the five authorized reads.

The archive's before/after hashes matched the private baseline. The original
backup was never accessed. No extraction, project opening, script execution from
the archive, Siemens application launch, network operation, installation, restore,
controller access, staging, commit or push occurred.

Validation: **30 tests passed**, comprising the 11 existing tests and 19 new
synthetic tests for source/text/binary/structured classification, malformed ZIPs,
paths/collisions/links, encryption and unsupported compression, header/CRC errors,
decompression/aggregate/ratio/metadata limits, baseline/allowlist checks, nested
archive rejection, unchanged input, worker timeout handling and Windows memory
limit enforcement. One initial XML-classification test found a self-closing-tag
recognition defect; it was fixed before any real payload inspection.

Remaining limitations: no Siemens parser or verified Siemens SDK is installed in
this repository; opaque binary formats and complete project semantics remain
unresolved. Synthetic test evidence does not imply general Siemens archive support.
Recommended next step is local review of these limited findings, followed by a
separately scoped authorization if further source analysis is wanted. No general
extraction or subsequent adapter phase was started. Safe code, tests and this
sanitized documentation are ready for review; private reports must remain ignored.

## Two-source structure analysis - 2026-10-22

Reinspection was limited to the two previously verified source-text members.
The original private baseline, exact two-member subset, archive selection,
ignore protection and worker confinement were verified before reads. The same
bounded reader retained all ZIP safety, size, ratio, chunk, memory and deadline
checks. Archive before/after SHA-256 matched the prior private baseline. No other
member payload was opened, and no raw member files were written to disk.

Verified lexical structure observations:

| Clearly delimited block type | Count |
| --- | ---: |
| DB | 3 |
| FC | 1 |
| OB | 0 |
| FB | 0 |
| UDT | 0 |

These counts cover only the two authorized sources; zero does not imply absence
from the project. Four declarations have matching delimiters and required body
markers under the conservative recognizer. No incomplete/tentative block candidate
was returned. Explicit identifiers, any symbolic declaration names, declaration
sections and variable declarations, source line ranges, reference locations and
warnings are retained in the existing ignored private report location only.

There are 24 explicit DB-address reference occurrences, not necessarily 24 unique
targets. No explicit CALL, UC or CC edge was recognized. Two invocation-like
expressions remain unresolved and are not treated as calls. Two STRUCT headings
and one VAR_INPUT heading were observed. Comments and quoted values do not
independently create executable-reference edges. Quoted symbolic targets are
accepted only in explicit declaration/call syntax contexts.

Added a conservative lexical structure recognizer and a narrower worker mode
that derives exactly two sources from the previous private classification report
and original allowlist. No new source format, archive member or binary schema
was assumed. Recognition covers common block/declaration delimiters and explicit
references; it does not constitute full STEP 7 grammar/type checking, compilation,
symbol resolution, runtime reachability, machine-behavior analysis or verification
of controller-loaded code. Invocation-like syntax, indirect calls, nested or
ambiguous declarations and unrecognized attributes remain unsupported or warned.

Validation: **42 tests passed** (30 prior tests plus 12 source-structure tests).
New synthetic coverage includes OB/FB/FC/DB/UDT declarations, multiline interfaces,
explicit calls/instances/address/type references, comment/string false positives,
malformed/incomplete syntax, BOM/encoding handling, byte bounds, unchanged input,
and a confined-worker test with a deliberately corrupt excluded member that is
not opened. Existing ZIP/resource-limit tests also passed. No dependencies were
installed. The private report contains no raw extracted payload file.

The two sources are sufficient for this partial block/declaration and explicit-
reference inventory, but insufficient for meaningful project-wide PLC logic or
call mapping. Broader source access or Siemens tools require a separate approved
scope. No further archive phase, general extraction, project opening, execution,
controller access, restore, data upload, commit or push was performed. Safe reader,
worker, lexical recognizer, synthetic tests and sanitized status changes are ready
for review; private reports must remain ignored.

## Approved offline ZIP batch execution - 2026-10-23

The user explicitly approved processing the complete reviewed batch under the
previously stated limits. After reconnecting, the implementation and original
42-test suite were verified present, and the expanded suite passed: **64 tests**.
A fresh metadata-only preflight and the private baseline checks matched the
reviewed archive before a baseline-bound local approval record was created.

Preflight: 403 entries, comprising 356 files and 47 directories. Declared output
was 8,785,752 bytes; the largest file was 1,719,783 bytes and the maximum declared
compression ratio was 98:1. No blocking metadata concern was found. Seven names
had potentially active/shortcut extensions; no such content was executed.
Filename hypotheses were kept distinct from verified payload classification.

Execution was approved and actually performed in one offline batch. **356 files
were copied, totaling 8,785,752 bytes**, into a newly created ignored run directory
using generated IDs and a confidential manifest. Directory hierarchy was retained
as manifest metadata rather than trusted filesystem destinations. Every file's
CRC and actual size was verified. All final output files matched manifest sizes,
and archive SHA-256 before/after matched the private baseline. No temporary pending
run remained. The original backup was never accessed or modified.

| Local classification | Files |
| --- | ---: |
| Readable STEP 7-style source text | 5 |
| Structured metadata | 1 |
| Other verified text, including empty text | 52 |
| Binary/unknown or beyond bounded classification budget | 298 |

Limited lexical source analysis observed 14 clearly delimited blocks: 6 DB,
5 OB, 1 FB and 2 FC, plus 33 explicit reference occurrences. These are syntax
observations only, not complete symbol resolution, controller-loaded program
verification, compilation, runtime behavior, or a complete PLC logic map.
No proprietary binary database, NC, drive or HMI format was labeled decoded.
No universal Siemens ARC parser or verified Siemens SDK is established here.

The reusable CLI defaults to dry-run. Execution requires both an explicit opt-in
and a private approval record matching the baseline and budgets. Metadata is
inventoried in one central-directory pass; each file uses a separate confined
worker. Limits remain 64 MiB per file, 512 MiB aggregate output, ratio <=100,
100,000 entries, 64 MiB central-directory metadata, 32 MiB report allowance,
64 MiB disk reserve, 256 MiB worker committed memory, ten seconds per worker,
and 600 seconds total by default. Recognized nested archives, unsupported methods,
encryption, unsafe paths/links/collisions and inconsistent headers fail closed.
No automatic safe-skip policy is used. Caught failures roll back only the current
run; final directories are published after whole-run verification and never
reused or overwritten. Hard termination can leave an unpublished pending folder.

Tests cover dry-run, approval gates, streaming limits, unsafe paths/collisions,
links/reparse points, bombs, output confinement, interruptions and rollback,
CRC errors, unsupported entries, fresh-run/no-overwrite behavior, disk/runtime
budgets, classification, and unchanged input, alongside prior reader/parser tests.
The workflow guide documents commands and limitations. All raw copies, original
member names, approval records, hashes, source identifiers and manifests remain
local and ignored. No installation, Siemens application launch, executable
payload execution, CNC/PLC connection, restore, upload, commit or push occurred.

Recommended next step: review the local text/source inventory and choose a
separately scoped format-specific adapter only where documentation and fixtures
support it. Opaque binaries remain undecoded. Safe source, synthetic tests and
sanitized documentation are ready for review; private outputs must stay ignored.

## Repeatable five-source PLC inventory - 2026-10-23

Implemented a source-only command/API consuming the existing approved extracted
run and its manifest. The original batch implementation and tests were present;
64 existing tests passed before changes. The old README scaffold statement was
corrected to describe the actual implemented stages and their limitations.
No archive was opened in this stage, and none of the 298 binary/unknown payloads,
other extracted text/XML payloads, original backups or Siemens applications was
opened. Manifest metadata was used to select exactly the five previously
classified readable sources, using generated file IDs rather than archive paths.

Validation enforces complete approved-manifest/baseline agreement, generated and
unique mappings, no path/reparse escape, 64 KiB per source and 256 KiB combined,
CRC and actual-size agreement, strict supported encoding, before/after selected
source hashes and unchanged manifest bytes. The worker retains a 256 MiB
committed-memory cap and ten-second deadline. Default behavior is read-only for
inputs; confidential JSON/Markdown reports are generated only in fresh ignored
local directories, never overwriting old reports. No raw source payload is
copied into tracked reports or logs. Excluded payloads are neither opened nor
statted by the source-analysis API.

Anonymized coverage, in deterministic private-report order:

| Source ordinal | OB | FB | FC | DB | UDT | Variables | Explicit calls | References / unique | Numeric addresses | I/Q; T/C mentions | Unresolved diagnostics | Validation |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| 1 | 0 | 0 | 0 | 1 | 0 | 3 | 0 | 0 / 0 | 0 | 0; 0 | 1 | Passed, unchanged |
| 2 | 5 | 0 | 0 | 0 | 0 | 76 | 5 | 6 / 6 | 0 | 0; 0 | 7 | Passed, unchanged |
| 3 | 0 | 1 | 1 | 2 | 0 | 40 | 2 | 5 / 4 | 10 | 0; 0 | 5 | Passed, unchanged |
| 4 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 / 0 | 0 | 0; 0 | 0 | Passed, unchanged |
| 5 | 0 | 0 | 1 | 2 | 0 | 15 | 0 | 24 / 2 | 0 | 0; 0 | 24 | Passed, unchanged |

Totals: 14 clearly delimited blocks (5 OB, 1 FB, 2 FC, 6 DB, no UDT in these
sources), 135 recognized variable declarations, seven explicit CALL occurrences,
35 reference occurrences, 12 unique block-level references and 11 directed graph
edges. No duplicate block declaration was found in these five sources. The ten
recognized numeric addresses are M-area mentions only; no physical I/O meaning
or read/write semantics is inferred. Zero recognized I/Q or timer/counter
mentions does not establish their absence from the complete PLC program.

References include seven CALL, two explicit instance operands, two explicit DB
open statements and 24 qualified DB references. Twenty-six reference occurrences
resolve to a unique declaration in the readable scope; nine point outside it.
A written numeric external target is an explicit mention, not a verified missing
block implementation. Symbolic targets without a unique supported declaration do
not gain resolved graph edges. Unique references use origin block, relationship
and target; graph edges exclude unresolved symbols and ambiguous definitions.
Unresolved counts are distinct source-line/reason pairs, not missing-block counts.

Evidence levels remain separate: explicit delimiters/declarations and supported
reference/address syntax were observed; indirect calls, unsupported declaration
constructs and invocation syntax remain diagnostic; symbolic/indexed DB offsets
are not guessed. All 24 qualified DB references lack a supported absolute numeric
offset under this recognizer. Active DB contexts for relative accesses are not
inferred. Body instruction semantics, reachability, controller-loaded logic,
hardware wiring and project completeness remain unknown. The recognizer is not
a full Siemens compiler, decompiler or proprietary binary-format decoder.

Validation: **89 tests passed** (64 prior plus 25 new synthetic tests). Coverage
includes OB/FB/FC/DB/UDT recognition, multiline declarations and AT syntax,
comments/nested comments/quoted false positives, mixed BOM encodings, duplicate
and absent targets, indirect or ambiguous calls, address mentions, malformed
syntax, traversal/reparse and output confinement, source bounds and CRC changes,
source-only selection, confidentiality of CLI output, unchanged inputs and
repeatability. An absent synthetic excluded binary demonstrates that the analysis
does not open excluded payloads. Two runs on the approved sources produced
byte-identical JSON and Markdown contents in separate new directories. Selected
source files and manifest bytes were unchanged before/after each run.

Safe source/API changes, synthetic tests, updated README, a source-analysis guide
and this sanitized status are ready for review. All confidential member names,
block identifiers, addresses, hashes, paths, variable/type details and graph
results remain ignored locally. No package installation, network transfer,
controller access, restore, archive-content execution, commit or push occurred.
Recommended next phase, only after separate approval: review the local unresolved
inventory and design a bounded evidence plan for missing/external declarations
or a documented offline export/format adapter. Current source files cannot prove
binary-only logic, external symbol tables, project configuration or runtime flow.
Do not expand into binary payloads, new archives or Siemens utilities implicitly.

## Evidence-backed reference review and adapter plan - 2026-10-23

Verified the prior baseline from authorized manifests/reports and the actual
implementation before changes: 356 previously extracted files, five approved
sources, 14 delimited blocks (5 OB, 1 FB, 2 FC, 6 DB), 135 variables, 35 reference
occurrences, 26 occurrences with a unique in-scope declaration and nine outside-scope target
occurrences. The existing suite passed **89 tests**. Metadata still records 298
binary/unknown or classification-limited files; none was opened or statted here.
No other extracted text/XML payload, archive, original backup or Siemens software
was accessed. Reading metadata does not reauthorize any excluded payload.

Implemented a private level-specific reference audit. Every unavailable/ambiguous
block target, unestablished qualified DB member path, indirect call and unsupported
invocation candidate records its origin where known, source location, relationship,
explicit written target when available and reason. Syntax diagnostics have their
own level. No item is labeled a proven missing implementation. New report schema
version 2 includes a qualified-DB evidence inventory, unresolved-reference ledger
and explicit metric definitions. All identifiers, field names, addresses, paths,
hashes, detailed metadata and report contents stay in fresh ignored local output.

| Metric | Verified previous stage | Current result |
| --- | ---: | ---: |
| Approved readable sources | 5 | 5 |
| Explicit reference occurrences | 35 | 35 |
| Occurrences resolving to compatible readable-scope declarations | 26 | 26 |
| Written targets outside readable scope | 9 | 9 |
| Unique block-level references | 12 | 12 |
| Directed graph edges | 11 | 11 |
| Qualified DB reference occurrences | 24 | 24 |
| Symbolic DB member identities supported by explicit field declarations | Not inventoried at member level | 21 |
| DB member-use identities not established in parsed declarations | Not inventoried at member level | 3 |
| Qualified DB occurrences without explicit absolute numeric offsets | 24 | 24 |
| Distinct source-line/reason diagnostic locations | 37 | 20 |
| Passing tests | 89 | 115 |

The 21 matched member-use occurrences are exact symbolic field matches in unique
DB declarations. They establish member identity only, not packing, byte offsets,
alignment, instance layout or machine behavior. The remaining three identities
are unestablished in this parsed scope, not proven absent implementations. Indexed,
nested, ambiguous and unavailable declarations do not gain inferred offsets.
All 24 absolute offsets remain unknown. Numeric absolute addresses are accepted
only when explicitly written; active DB contexts are never propagated by guess.
The legacy DB relationship label denotes qualification, not guaranteed addressing.

The diagnostic reduction reflects removal of misleading generic offset diagnostics
where symbolic member identity is supported. It is not recovery of 17 blocks or
resolution of the nine external target occurrences. Unresolved inventory levels
include nine unavailable-target occurrences, three unestablished member paths,
four unsupported invocation candidates and 20 diagnostic locations. These levels
can describe overlapping evidence and must not be summed into a missing-block
count. Occurrences, unique references, graph edges and diagnostics remain separate.

Additional bounded recognizer safeguards check compatible kinds for symbolic
calls, DB-open and instance references; balanced invocation delimiters; quoted
keyword-like symbols; statement boundaries for indirect-expression evidence; and
exact field spelling/duplicate/declaration-scope ambiguity. An explicit FB call
and instance operand identify written references without proving their layout.
No parser for proprietary binaries, project database schema or SDK was added.

Validation: **115 tests passed**, including the original 89 and 26 new synthetic
reference-audit/forbidden-read tests. Coverage includes supported symbolic/member
resolution, external/ambiguous and duplicate declarations, absolute/indexed DB
forms, indirect calls, malformed invocations, multiline declarations, quoted and
commented false positives, compatible kinds, deterministic evidence, unchanged
inputs, and forbidden open/stat of excluded binary, XML and other text payloads.
Existing confinement/resource/output tests also passed. Two final real-source runs
produced identical JSON and Markdown contents in separate ignored directories.
All five selected source hashes and manifest hash match the previous stage, and
before/after checks passed. Archives and excluded payloads were not opened.

Updated the source-analysis guide and created a format-adapter plan separating
verified results, documented capabilities, filename hypotheses and unknowns. The
plan specifies architecture, version evidence, input/resource limits, output
schemas, validation requirements and separate approval boundaries for each
candidate. Reviewed local documentation supports S7-SCL ASCII import/export and
SINUMERIK binary/punched-tape export options; it does not establish an implemented
compiled-block decoder, project export SDK, drive/HMI schema or universal ARC parser.
No planned adapter was represented as implemented or validated. No tool launch,
installation, network transfer, controller access, restore, commit or push occurred.

Recommended next bounded phase: a documentation-only check of a specific Classic
STEP 7 offline text-export capability, alongside local review of the remaining
source diagnostics. Opening a project, launching a utility or reading any extra
payload would require a sanitized metadata-only preflight and explicit separate
approval. This stage grants no expanded payload scope. Safe source/tests and the
three sanitized documentation files are ready for review; confidential outputs
remain ignored and must never be included in a commit.

## Three unestablished DB member uses — 2026-10-23

Verified the approved five-source manifest, previous private report schema,
baseline metrics and source/manifest hash equality. Diagnosed all three remaining
member-use identities: each has one unique DB declaration, no exact parsed field
match (including no case-only match), and no exact member token in that DB's
declaration region. All three qualifications are simple; candidate declarations
have no parser warnings. No evidence justifies a grammar enhancement or invented
mapping. All three remain unknown, without proving a missing implementation.

Added a private declaration-evidence diagnostic ledger and seven synthetic tests;
no member-resolution rules changed. Fresh ignored reports contain the three-row
investigation and the evidence required next. The format-adapter plan is unchanged
because this finding establishes no new format capability.

Before/after counts remain: **21/24** member-use identities established, **3/24**
unestablished; **24/24** absolute offsets unknown; **26/35** block-reference
occurrences resolved within scope, **9/35** outside; **12** unique block references,
**11** graph edges and **20** diagnostic locations. These are distinct metrics.

Validation: **122 tests passed**. The initial 115-test attempt encountered Windows
temporary-directory permissions; all 115 baseline tests passed after selecting
the permitted temporary directory, followed by all 122 final tests. Two bounded
source-only runs produced identical report content. All five approved inputs and
the manifest match prior hashes and remain unchanged. No archive was reopened;
excluded payloads remained unopened and uninspected. No installation, Siemens
launch, network transfer, commit or push occurred.

Next smallest step: obtain authoritative matching DB source declarations or an
explicit symbol/export mapping through a separately approved scope. This run
stops before that expansion. Review the safe code/tests and sanitized documents;
private reports must remain ignored.

## STEP 7 Classic project reader and AWL recovery added

A legacy STEP 7 V5 project delivered as a plain ZIP (carrying `ombstx/`, `sdb/`,
`YDBs/`, `XUTILS/`, `s7asrcom/`) is now readable end-to-end without Siemens software.
New code: `src/arc_analyser/step7/` (`s7_dbf`, `s7_project`, `s7_awl`,
`s7_dotnet_awl`, `mc7dis.c`), plus `tools/s7awl/` for the optional .NET exporter.

Verified facts, all evidenced in `docs/STEP7_PROJECT_FORMAT.md`:

* `BAUSTEIN.DBF` + `SUBBLK.DBF` are dBase III tables that enumerate every block;
  `TYP` 8=OB, 10=DB, 12=FC, 13=SFC, 14=FB, 27=VAT, 0=UDT. The sample project holds
  162 blocks (54 FC, 18 FB, 5 OB, 60 DB, 11 SFC, 11 UDT, 3 VAT) — a regex over the
  archive bytes over-counted FCs as 65, so the catalog is authoritative.
* Archives can carry two copies of the same project; block counts must be taken per
  `ombstx/offline/<n>` and never summed across copies.
* `SUBBLK.DBT` memo entries are `ff ff` + u16 header (8) + u32 length + payload. The
  declared length equals `MC5LEN`/`SSBLEN`/`ADDLEN`; reading to EOF returns the whole
  memo file (162,304 B) instead of one part (788 B) and is the failure mode guarded
  against here.
* Part codes resolved: `00019` titles, `00005` library/parameter names, `00065`
  reference list, `00012` code payload.
* `XR*.DBF` `OPTYPE` resolved for 2=I, 3=Q, 4=M, 5=DB access, 12=FC call, 13=FB call;
  8/9/14 remain unresolved and are reported verbatim.
* Instruction-level AWL/STL is recoverable with two independent decoders, both
  offline: `DotNetSiemensPLCToolBoxLibrary` (symbolic; 159/162 blocks exported, only
  the VAT tables have no source) and `rz-libmc7` (linear MC7). Operator counts agree
  exactly for 39/72 FC/FB blocks; the remainder are explained by know-how protection
  and standard-library jump tables, not by silent disagreement.
* Cross-check discipline: a decode must agree with the block's stored reference list
  (part `00065`) and the xref `DBNB` set. Decoded listings are reported as read-only
  reconstructions and must be confirmed in SIMATIC Manager before maintenance use.

Validation: the suite runs `PYTHONPATH=src python -m unittest discover -s tests -v`
on Python 3.11+ — the STEP 7 fixtures are synthetic DBF/DBT tables, so no archive or
machine data is required and no project content is committed. No controller was
contacted, nothing was extracted into the repository, and no proprietary decoder is
bundled.


## Route B decoder start-up fixed - 2027-01-01

* `s7_awl` stopped with `No module named 's7_dbf'` when run as documented, because of an
  unused absolute import. The import is removed.
* `mc7dis` in the current folder was found but then failed to start, because its bare name
  was looked up on `PATH`. The path is now absolute, and `PATH` is searched as a fallback.
* Checked on Linux with `mc7dis` built from rz-libmc7 `111b189`, on the synthetic FC67
  project only. Not checked on Windows or on a real project in this change.
