# Supabricks delivery status

[Documentation home](../README.md) · [Stack overview](../stack.md) ·
[Implementation plan index](README.md)

Reconciled 2026-09-25. [Platform #86](https://github.com/supabricks/platform/pull/86)
tracks SY08 integration; [#89](https://github.com/supabricks/platform/pull/89)
merged profiling, retained CPU-scaling evidence, the SP00–SP12 plan and CI repairs
into that branch. Source integration does not qualify a new archive. Earlier
fresh-build latency/console failures and subsequent fixes remain in the SY08 ledger;
the historical exact-alpha.36 receipts below retain their original scope.
UC00–UC09 and the planned SY00–SY08 scope are implemented. The exact alpha.36
archives passed Linux/macOS local-owner and Linux governed qualification. The
[SY08 evidence ledger](../architecture/sy08-installed-sync.md) retains archive
identities, combined R04/SY08 evidence, the ingress receipt and measured limits.
[UC09.8 / alpha.35](../architecture/uc098-governed-release.md) remains historical evidence.
This page records delivered scope. Older dated design sections describe their
starting point and original acceptance criteria, not the current backlog.

| Workstream | Delivered state | Evidence / current boundary |
| --- | --- | --- |
| P00 / E01 / P01–P06 | Merged: PG17.8/Neon native engine, local state/supervision, branches, connections, CLI and MCP | Native engine, runtime and installed application gates retained |
| A00–A03 | Merged: frozen exports, atomic Delta/Parquet epochs and Sail sessions | Read-only analytical SQL over explicit snapshots; triggered/continuous incrementality is delivered by SY00–SY08 |
| R01–R03 | Merged for localhost: installer, complete offline runtime, stopped-cell backup/restore and upgrades | Public delivery and physical failure qualification remain separate |
| C01–C03 / I00–I03 | Merged: separate console, PostgreSQL/Spark workspaces and device file ingestion | CSV/TSV, JSON/JSONL/document and Parquet; new PostgreSQL destinations |
| N00–N06 / NE00–NE06 | Merged, including holistic repairs: browser notebooks and managed project environments | Separate kernels, dependency locks, package controls, offline bundles and cold restores |
| R04 | Merged in #44: combined local release evidence and installed demo | Both alpha.16 archives qualified; 29 CI checks, 39 browser and 39 ingestion checks per target |
| Controlled Sail source build | Merged in platform #45; both alpha.17 archives qualified, 33 final CI checks passed | `supabricks/sail` at the reviewed 0.7.1 commit; deployed Sail wheels are built from source |
| Project packaging PK00–PK08 | PK00 merged in #46; PK01 inspection merged in #47; PK02 source packaging merged in #48; PK03 deployment identities merged in #49; PK04 plan/apply merged in #50; PK05 offline bundles and bounded initialization merged in #51; PK06 console packaging merged in platform #52 and console #5; PK07 merged in platform #53 and fully qualified on alpha.24; PK08 typed logical table-data profile merged in #54; alpha.25 failed; inherited gates now qualified on alpha.34 | [Architecture](../architecture/project-packaging.md), [research](../research/project-packaging-industry.md), [slice plan](project-packaging-implementation.md); OSS Unity Catalog local profile qualified in UC08; governed access subsequently delivered in UC09 |
| Console project creation | Merged in platform #55 and console #6 | Browser-created project with selected main database; mandatory project ownership; alpha.26 failed; workflow now qualified on alpha.34 |
| Open-source Unity Catalog | UC00 merged in platform #56, Linux/macOS qualified (14 checks each); UC01 merged in #57 with both native offline suites qualified; UC02 merged in #58 with both native catalog suites passed; UC03 merged in platform #59 and Unity Catalog #3, Linux/macOS native catalog suites passed; UC04 merged in #60 with required checks and both native catalog suites passed; UC05 merged in #61 with required checks and both native catalog suites passed; UC06 merged in platform #62 and console #7; required checks and both native catalog/browser suites passed; UC07 merged in platform #63 with required checks and both native catalog/browser/recovery suites passed, including Linux ENOSPC; UC08 merged in platform #64 (`c44fab5`) with alpha.34 exact archives qualified; UC09.0 / IAM00 merged in #66; UC09.1 identity/login merged in #67; UC09.2 merged in #68; UC09.3 merged in #69; UC09.4 merged in #70; UC09.5 merged in #71; UC09.6 revocation/audit/recovery merged in #72; UC09.7 signed-in console merged in platform #73 / console #10; UC09.8 merged in platform #74 / console #11–#12, with complete alpha.35 R04 acceptance and Linux shared-server qualification | [UC00 capability report](../architecture/uc00-catalog-probe.md), [UC00–UC09 plan](unity-catalog-implementation.md): local catalog workflow and Linux governed access complete; [exact-archive evidence](../architecture/uc098-governed-release.md) |
| SY00–SY08 | SY00 probe complete: Linux/macOS exact-alpha.35 checks passed; SY01 managed snapshot policies/scheduling implemented; [SY02 durable capture merged (#80)](https://github.com/supabricks/platform/pull/80); [SY03 incremental epochs merged (#81)](https://github.com/supabricks/platform/pull/81); [SY04 local triggered sync merged (#82)](https://github.com/supabricks/platform/pull/82); [SY05 bounded local continuous sync merged (#83)](https://github.com/supabricks/platform/pull/83); [SY06 shared controls and governed service authority](../architecture/sy06-sync-surfaces.md) implemented (service-bound capture and immutable epoch views; [platform #84 merged](https://github.com/supabricks/platform/pull/84), [console #14 merged](https://github.com/supabricks/console/pull/14)); [SY07 recovery and storage maintenance](../architecture/sy07-sync-hardening.md) merged in [#85](https://github.com/supabricks/platform/pull/85); required checks and both Linux/macOS native suites passed; [SY08 exact installed qualification](../architecture/sy08-installed-sync.md) passed all 33 release jobs for alpha.36 in #86 | [Managed analytical synchronization](analytical-sync-implementation.md): PostgreSQL → analytics first; incremental triggered/continuous modes, bounded capture and recovery; [SY00 decisions](../architecture/sy00-capture-probe.md), [SY01 contract](../architecture/sy01-managed-snapshots.md), [SY02 contract](../architecture/sy02-durable-capture.md), [SY03 contract](../architecture/sy03-incremental-epochs.md), [SY04 contract](../architecture/sy04-triggered-sync.md), [SY05 contract](../architecture/sy05-continuous-sync.md); reverse sync deferred |
| SP00–SP12 performance follow-up | **Frozen 2026-10-06 pending E2E results; #169 open; no active SP trials.** [Freeze record](../architecture/sync-performance-freeze.md). SP00 merged in [#95](https://github.com/supabricks/platform/pull/95); SP01 merged in [#97](https://github.com/supabricks/platform/pull/97); SP02 merged in [#103](https://github.com/supabricks/platform/pull/103); SP03a merged in [#109](https://github.com/supabricks/platform/pull/109); SP03b merged in [#111](https://github.com/supabricks/platform/pull/111); SP04 merged in [#117](https://github.com/supabricks/platform/pull/117); SP05 merged, tuning deferred; SP06–SP08 merged in [#132](https://github.com/supabricks/platform/pull/132); SP07 source patch deferred; SP09a merged via [#142](https://github.com/supabricks/platform/pull/142); SP09b [assessed](../architecture/sync-performance-sp09b.md), concurrency deferred because the current workload is not CPU-bound; [SP10a](../architecture/sync-performance-sp10a.md) measured and accepted; [SP10b](../architecture/sync-performance-sp10b.md) measured and reviewed (108 fixtures; IPC cost retained; release CI limitations open); [SP10c](../architecture/sync-performance-sp10c.md) initial campaign stopped; owner race [#153](https://github.com/supabricks/platform/issues/153) correction completed 108 accepted fixtures; RocksDB retirement race [#154](https://github.com/supabricks/platform/issues/154) fixed with native stress, platform CI and installed screens in [#150](https://github.com/supabricks/platform/pull/150); the refreshed SP10c campaign completed 324 comparison fixtures, then its first sustained arm stopped on [#156](https://github.com/supabricks/platform/issues/156); the [bounded history correction](../architecture/sync-history-retention.md) passes source/recovery and four installed checks; the sustained rerun crossed the history limit but stopped on [#157](https://github.com/supabricks/platform/issues/157) capture maintenance backpressure; its correction passes source tests and five installed checks; the [October 5 review](../architecture/sync-performance-evidence/2026-10-05-sp10c-review/README.md) verifies 324 comparison fixtures, 24 correction trials and a corrected 30-minute SQLite-owner run at 1,249.877 rows/s / 4.269-second p95; retain SQLite, no RocksDB benefit; two sustained comparison arms remain missing; [SP11](../architecture/sync-performance-sp11.md) #168 memory correction passed six 15-minute trials and the one-hour memory screen; one-hour throughput/freshness failed [#169](https://github.com/supabricks/platform/issues/169); catalog-31 generation-reference index passes installed validation; fresh one-hour-first qualification failed throughput (800.951 rows/s) while freshness passed (worst-window p95 4.817 s); original-disk durable-commit slowdown reproduced; second-NVMe group-commit screen passes at 1,249.923 rows/s / 2.920-second p95; launch 05 stopped on late throughput windows despite 1,204.238 rows/s overall and 3.754-second p95; 0/8 accepted; remaining maintenance/pressure/scaling/recovery gates pending; SP12 planned | [SP00 report](../architecture/sp00-reproducible-comparisons.md); [SP01 report](../architecture/sp01-journal-contention-recovery.md): 24 mandatory + six follow-up trials per slice; SP01 removes observed BUSY resync failures but does not raise throughput. [SP02 report](../architecture/sp02-durable-capture-groups.md): 24 mandatory trials, 24 profiler controls, 33 component trials; capture ~30 → 343–344 transactions/s and overload completion 0/6 → 6/6 at 684–689 actual changed rows/s. [SP03a report](../architecture/sync-performance-sp03a.md): both installed platforms already load fixed SQLite, 24 mandatory + 18 control + nine component trials pass; no upgrade or speedup. [SP03b report](../architecture/sync-performance-sp03b.md): capture WAL/FULL improves achieved overload input 8–9%, with measured CPU and physical-storage costs. [SP04 report and evidence](../architecture/sync-performance-sp04.md). [SP05 assessment](../architecture/sync-performance-sp05.md): short profiles do not establish a maintenance bottleneck; no runtime change or speedup claim; repeated reclamation/rotation/pin pressure remains required in SP11. [SP06 final disposition](../architecture/sync-performance-sp06.md): eight-client source qualified, 102 accepted trials, earlier 8-core input misses retained; no blanket throughput qualification. [Implementation plan](sync-performance-implementation.md): per-slice measured contributions toward sustained 1,000 changed rows/s and five-second p95 in a declared local profile; no expanded release claim |
| Platform API AP00–AP01 | AP00 foundations (specification, router on the daemon, shared behaviour, test harness, `api` workflow) in [#317](https://github.com/supabricks/platform/pull/317); AP01 Project in [#319](https://github.com/supabricks/platform/pull/319): `projects` and `operations` are `complete`, ten operations served, catalog 32 | [Plan](platform-api-implementation.md); contract in `api/`; 377 API tests against a real server (local owner and signed-in callers) on Linux and macOS in the `api` workflow, two of them engine-backed and run locally only; project map (#321), recent items (#286) and the delete cascade (#320) remain open |
| Platform API AP02 | Databases: `databases` is `complete`, nine operations served (list, get, create, rename, delete, suspend, resume, connection details, credentials), catalog 33. A database is a root branch; every change is local-profile only | [Plan](platform-api-implementation.md#ap02-databases); 574 API tests, four of them engine-backed and now run in CI by the `engines` job of the `api` workflow; governed changes (#322), cascade delete (#323), compute sizes (#244), idle timeout (#245), storage (#246) and pooled connections (#252) remain open |
| Platform API AP03 | Branches: `branches` is `complete`, eight operations served (list, get, create at head, time or log position, rename and expiry, delete, suspend, resume, set default). The default branch is one per project; every change is local-profile only | [Plan](platform-api-implementation.md#ap03-branches); four engine-backed tests; governed changes (#325), a default per database (#326), reset (#256), restore window (#254), schema diff (#255) and cascade delete (#323) remain open |
| Platform API AP04 | SQL: `sql` is `complete`, eight operations served (run, read and cancel a statement; list, get, create, change and delete a saved query). A statement is one SQL statement within fixed limits, kept in memory for ten minutes; the whole domain is local-profile only | [Plan](platform-api-implementation.md#ap04-sql); thirteen engine-backed tests; scripts, plans and history (#261), governed servers (#328) and saved query folders (#329) remain open |
| Platform API AP05 | Tables: `tables` is `complete`, three operations served (list tables and views, describe a table, read its rows by page with sort and filters). The server writes the SQL; a read that needs PostgreSQL no longer makes the daemon wait. Local-profile only | [Plan](platform-api-implementation.md#ap05-tables); ten engine-backed tests; row edits (#258), reviewed DDL (#259), fuller introspection (#260) and governed servers (#328) remain open |
| Platform API AP06 | Imports: `imports` is `complete`, eleven operations served (declare a file, send its bytes, inspect, load into a new table, history, cancel, retry). A transport streams a file to the daemon in pieces. Local-profile only | [Plan](platform-api-implementation.md#ap06-imports); loads checked on real PostgreSQL; append and replace (#311), remote sources (#312), analytical import (#313) and governed servers (#332) remain open |
| Platform API AP07 (in progress) | Administration: a branch's application role gets a new password (`resetDatabaseCredentials`), and `roles` is `complete` with seven operations (list, create with a password shown once, read with privileges by schema, change login and access level, new password, set privileges, delete). `extensions` is `complete` with three operations (list what the engine ships, enable, disable). Local-profile only | [Plan](platform-api-implementation.md#ap07-administration-and-observability); both checked on real PostgreSQL by connecting as the roles; which extensions a release bundles (#253) is undecided; metrics (#247) and query activity (#248) are next |
| Platform API AP08 | Backups: `backups` is `complete` with seven operations. A backup is a point of a branch that storage keeps, taken while the database runs and held without a compute; it is listed, taken, deleted and restored as a new branch, and a per-database schedule takes and removes its own. Local-profile changes only | [Plan](platform-api-implementation.md#ap08-backups-and-restore); checked on real PostgreSQL by restoring and reading the data; kept on the same disk as the database, so the offline recovery bundle is still what leaves the machine; restore in place and an off-machine destination remain (#296) |
| Platform API AP09 | Sync: `sync` is `complete` with fourteen operations over the platform's sync policies, which the API calls pipelines: list, create, read, change, pause, resume, delete, runs, run now, cancel, a reviewed resync and a source check. Local-profile only | [Plan](platform-api-implementation.md#ap09-sync); snapshot, triggered and continuous pipelines run on real PostgreSQL in the tests; per-table state, lag history and run counts do not exist (#347); one incremental pipeline per installation (#350); governed servers wait on #348 |
| W01 / hosted console | Deliberately deferred | No production `supabricks.io/install.sh` or hosted console transport yet |
| EQ00–EQ06 end to end analytics | **EQ00 started 2026-10-06 ahead of frozen SP work, by user direction**; [input/admission pilot complete](../architecture/tpcds-eq00.md): SF1 19.56M rows / 1.253 GB; EQ00 baseline rejected 23/24 tables; [EQ01/#170 candidate](../architecture/eq01-composite-keys.md) passes local composite correctness, improves admission to 8/24; [EQ01/#171 candidate](../architecture/eq01-date-char.md) passes native DATE/CHAR pipeline and reference-query checks and admits/bootstraps all 24 schemas; all nine DATE/CHAR scalar controls pass equality/cleanup, with source-commit stalls tracked in #176 and client metadata round trips in #175; exact archive CI remains a merge gate; [EQ02 load pilots](../architecture/eq02-sf1.md) resumed: row-prefix fix #178 passes 144 worker tests; separate attempts track Latin-1 import #179 and WAL overrun #180; publication-windowed SF1 load controls WAL; [#182 bounded lookup correction](../architecture/eq02-key-pruning.md) passes 147 worker tests and six installed suites, then attempt 05 reaches 1.95M committed / 1.89M published rows before post-compaction merge stalls (#184), reproduced with pre-fix runtime; [bounded Delta correction](../architecture/eq02-bounded-merge.md) passes retained replays, 147 worker tests and 26 installed checks; complete source-first/single-partition implementation crosses the old failures after the first candidate exposed a target hash-build allocation failure in attempt 06; attempt 07 reaches 5.38M committed rows then exposes compaction temporary-file race #185; its bounded retry passes 150 worker tests and installed recovery/continuous checks, attempt 08 reaches 12.75M committed rows then exhausts its two-hour deadline; [publication scheduling correction #186](../architecture/eq02-publication-verification.md) passes matched daemon measurements and all 12 installed checks; attempt 09 reaches 13.63M committed rows then stops on merge memory blocker #189; [proven-new-key append](../architecture/eq02-new-key-append.md) passes retained replay, large-table controls and all 31 installed checks; attempt 10 reaches 17.19M committed / 17.13M published rows then fails compaction disk admission #193; its retained replay passes the capacity correction, then append-only rollover #194 and wide-row writer memory #195 pass 34 installed checks; [attempt 11 and full SQL results](../architecture/eq02-sf1-results.md): all 19,557,335 rows loaded/published in 4,431.262 s, #196 restart fixed, exact equality for all 24 tables, 103/103 product statements attempted, 90 executed, 69 correct after order review; originally 34 tracked query failures/mismatches (#197–#200); [decimal AVG candidate #200](../architecture/eq02-decimal-avg.md) now passes paired retained-SF1 qualification: 78/103 correct, all nine value mismatches fixed, 25 unresolved (#197–#199), affected-query time 11.601 → 11.618 s; [decimal arithmetic candidate #199](../architecture/eq02-decimal-types.md) fixes all 12 type mismatches: 90/103 correct, 13 unresolved (#197–#198), no regressions, affected-query time 12.747 → 12.655 s; CI repairs passed all 54 checks and #183 merged into its existing EQ01 base; #204 and Sail #2 merged for AVG; no larger-scale qualification yet | [TPC-DS qualification plan](tpcds-end-to-end-qualification.md): load PostgreSQL with sync active, qualify schema/types and full query coverage, verify against Apache Spark, and measure dataset/resource/concurrency scaling through the product analytical path |
| V01 / L01 | Optional follow-ons | Thin VS Code integration and direct analytical datasets are not prerequisites for the delivered local preview |

[R04 run 34762457678](https://github.com/supabricks/platform/actions/runs/34762457678)
qualified tested merge `1f7f844ab9aa87579e0233fa7ddf8166b612ef2b`, console
`70af6a2fd2cf17b3a93cbc1bfb72025b2892cc60`, catalog 10 and PG17.8. Its
`r04-evidence` artifact records 13 reports / 212 checks on Linux x86_64 and
11 reports / 204 checks on macOS arm64. These are checks across suites, not
counts of distinct product features. It is predecessor evidence for alpha.17;
a changed release must pass its own complete archive gates.

Alpha.17 [run 34767244500](https://github.com/supabricks/platform/actions/runs/34767244500)
qualified tested merge `f2812627ad6004c88565a73afb7599c652724b4f`, retaining the
console pin and report/check totals above. Its 33 checks passed after an unchanged
macOS environment-console retry; the original offline-import timeout and duplicate
report-artifact cleanup are recorded in [PR #45](https://github.com/supabricks/platform/pull/45).

PK01–PK05 merged after their required merge checks and both native-cell suites
passed. Alpha.18 (#47) qualified both archives in
[run 35452363471](https://github.com/supabricks/platform/actions/runs/35452363471).
Alpha.19 (#48) also completed all 33 checks and its combined archive evidence in
[run 35453510718](https://github.com/supabricks/platform/actions/runs/35453510718),
tested merge `e94eaa66732ccd1b60073df2ac346391ffd0d59f`. It was the fully qualified predecessor before alpha.24. Alpha.20 archive qualification failed in both NE06 lifecycle
jobs: the restore fixture moved its checkout without PK03's required explicit
reattach. PK05 updated that harness; later candidates had to rerun the complete gate.
Alpha.21 also failed its complete archive gate (baseline, macOS notebook and both environment lifecycle jobs); it is not qualified.
PK05 targets alpha.22/catalog 13; its retained baseline failed in Linux database preparation and macOS bundle export. PK07 corrects retryable database startup handling and the macOS fixture's noncanonical output path; alpha.22 is not fully qualified.
PK06 targets alpha.23/catalog 13 with the extracted console packaging workflow;
it is merged, but archive qualification has failed Linux/macOS baseline checks
and the macOS console apply check. PK07 includes fixes for retryable database
startup and canonical export paths. The original console failure's cause was not
confirmed; the current alpha.34 macOS console gate has passed. Its contract is tracked in the
[PK06 contract](../architecture/pk06-console-projects.md).

The qualified browser is Chromium on both targets. Linux qualification uses
an unprivileged minimal container / loopback-only namespace; macOS uses an
Apple Silicon runner with external networking and Homebrew denied. This does
not establish a factory-clean physical laptop trial, actual reboot/power-loss
durability, or support for other browsers/operating systems.

Public hosting, publisher signing/notarization, transitive redistribution audit,
and physical-machine/reboot/power-loss qualification remain open. UC08 alpha.34 now qualifies project portability and PK08 logical table-data transfer with the complete local workflow.
Expanded logical data profiles, additional governed deployment profiles,
HA/distributed execution, upstream-only PostgreSQL, custom Scintilla and PGlite
synchronization require separately scoped work. The first local preview never
promised those enterprise capabilities.

The obsolete legacy Kubernetes UI removal PR #1 was closed without merging on
2026-09-13. The new console lives in `supabricks/console`; the legacy operator
and its existing regression gates remain separate from the native product.

PK07 alpha.24/catalog 13 is merged in [platform #53](https://github.com/supabricks/platform/pull/53)
(`87f4898`). Both native archives and the complete R04 evidence gate passed
[run 35484139360](https://github.com/supabricks/platform/actions/runs/35484139360),
tested head `6ab87e0`. This was the packaging workstream's qualified predecessor; alpha.34 supersedes it. Historical macOS reports used
an overly broad network policy and do not establish offline execution; UC08
corrects that claim and qualifies the current candidate under the strict policy.
The earlier alpha.24 harness and ownership failures were corrected and rerun.

PK08 targets alpha.25/catalog 13 with the bounded `.sbdata` PostgreSQL table-data
companion, typed schema fidelity and transactional import receipts. Native checks
passed before merge; complete alpha.25 archive qualification failed. UC08 passes the inherited
logical-data and packaging gates on alpha.34; alpha.25 itself remains unqualified. See the
[contract](../architecture/pk08-logical-data.md) and
[installed walkthrough](../handbook/project-data.md).

Console project creation follow-up is merged in platform #55 and console #6,
targeting alpha.26/catalog 13; full release qualification failed. A browser form
creates a format-2 project, provisions and selects `main`, and opens the workspace.
The console home rejects asset work; project ownership remains mandatory for all
user-created assets. See the [walkthrough](../handbook/project-creation.md).

The historical [alpha.25 run](https://github.com/supabricks/platform/actions/runs/35495263448)
and [alpha.26 run](https://github.com/supabricks/platform/actions/runs/35496334403)
both concluded failure. Alpha.25 includes macOS notebook/Spark and snapshot-export
failures; alpha.26 failed Linux assembly. Required merge checks passing does not
qualify either archive. UC08 resolves the inherited
gates on the exact alpha.34 candidate below without retroactively qualifying
either failed archive.

UC01 alpha.27 assembled both native archives, but [run 35529510028](https://github.com/supabricks/platform/actions/runs/35529510028) failed when qualification setup selected stale alpha.26 filenames. UC02 corrects the script defaults for alpha.28/control schema 14; neither historical candidate is a qualified release.

UC02 alpha.28 built both archives and passed fresh macOS, console, ingestion, notebook and package checks. [Run 35533526822](https://github.com/supabricks/platform/actions/runs/35533526822) still failed upgrade/recovery/environment lifecycle on strict component inventory compatibility, project qualification during installer upgrade, and Linux offline tracing (external destination `168.63.129.16`). UC08 resolves these inherited gates on alpha.34; alpha.28/alpha.29 remain unqualified.

UC08 alpha.34 is qualified in [combined collector run 35593587805](https://github.com/supabricks/platform/actions/runs/35593587805),
using exact archives from [35585995786](https://github.com/supabricks/platform/actions/runs/35585995786),
tested merge `a89d0484e284ca403309055939031211ac84eaaa`. The original run passed 28
jobs and failed macOS portability predecessor preparation twice. A corrected
qualification-only guard then passed all 15 portability checks and the complete
collector, with no archive changes. Linux has 16 reports / 258 top-level checks;
macOS has 14 / 245. Catalog coverage additionally includes 37 service and 11
browser scenarios per target, plus 10 Linux / 9 macOS recovery scenarios, with
zero leaked descendants. The Linux trace recorded 6,029 destinations and no
external attempts. The [UC08 evidence and retry ledger](../architecture/uc08-release-qualification.md)
records source pins, archive hashes, resource costs and the explicit historical
macOS predecessor isolation boundary. UC00–UC08's local-owner milestone is
merged and qualified. UC09 subsequently delivered IAM, authorization, isolated
execution, governed data access, recovery and the signed-in console through
platform #66–#74 and console #10–#12. Alpha.35 passed all inherited archive gates
and the Linux governed profile in [run 35700396118](https://github.com/supabricks/platform/actions/runs/35700396118).
The [retained UC09.8 evidence](../architecture/uc098-governed-release.md) records
all 46 governed suite checks, bounded revocation, concurrent resource measurements
and zero cleanup leaks on the dedicated host envelope. macOS remains local-owner
only. Shared ingress requires the exact installed archive’s reviewed R04 receipt.
