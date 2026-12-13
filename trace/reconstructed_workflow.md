# PC-338 research record

**Reconstructed from retained research files on 13 December 2026.** The original Codex conversation export with its complete prompts, replies, tool calls and outputs was unavailable. This record identifies original files and captured outputs, explains how the commands were identified, and separates them from a later recorded audit. We ask the reviewers to assess whether this evidence is sufficient for this case.

The contributor directed the investigation and ran the registered checker on a Mac. Codex in ChatGPT assisted with the theory, simulation code, numerical experiments, analysis and documentation. The checker's result was **L3, −18,306**, relative to the zero Bessel reference. The [forecast](../submission/forecast.json) remains unchanged.

## What reviewers can check

- [Retained output index](reconstructed_steps.jsonl) lists 14 stages. Each entry gives a command, the basis for attributing it, and the path and hash of its actual output. Command descriptions were assembled later from scripts and logs. Entry 2 gives an equivalent command inferred from the files. The index does not reproduce the chat.
- [File inventory](archive_inventory.csv) records the size, SHA-256 and original ZIP time for 584 archive entries. For 582 files the source copies were still present and matched their archived bytes. Their file modification times are recorded separately in UTC. The two archive manifests were generated inside the ZIP files and have no matching source file time.
- [Saved file milestones](milestones.csv) gives recorded save times and source hashes for the pilot, validation, forecast, local wrapper and first solution package. The last two are referenced by digest. Their original files are outside this package.
- [Mac terminal excerpt](mac_terminal_excerpt.txt) reproduces the contributor's command and verdict with personal paths and progress lines removed. [The checker output](../check_output.txt) contains just the supplied JSON verdict. If present, **mac_run.json** was created from the local wrapper's original run record after comparing both local files byte for byte.
- [Verification log](verify_log.jsonl) records two genuine post-verdict commands, their UTC start and finish times, their outputs and exit codes. [The earlier reproduction log](../evidence/reproduction_log.txt) is also post-verdict. Both use independently generated simulations. Neither repeats the registered replay.

## Timeline and decisions

All times below refer to 13 December 2026 in UTC, displayed to the second. They come from recorded file modification or saved-copy times unless a command log is specified. ZIP headers store local clock readings with two-second precision and no timezone. We have preserved those readings separately. File timestamps can change when a script rewrites a file.

| Time | Event and evidence |
|---|---|
| 20:00:23 | The [coarse pilot](outputs/01_coarse.log) recorded a Hamiltonian drift as large as 0.61. We refined the calculation. |
| 20:01:04 and 20:04:49 | The pilot protocol and secondary hypothesis were recorded. The moment-based model followed inspection of the 24 development waves. Both protocol files are in the first archive. |
| 20:14:18 | The [pilot analysis](outputs/05_pilot_analysis.txt) recorded two failed worst-case scores, +174,679 and +39,530. The [resolution diagnostic](outputs/08_diagnostic_clean.txt) motivated the next method. |
| 20:16:48 | The [pilot archive](../evidence/PC338_Research_Package.zip) was saved. Its 64 previously examined pairs became development data for the new forecast. |
| 20:19:34–20:19:37 | The [fitting script](../derivation/fit.py), forecast and target probabilities were written. The model removes the estimated numerical shift and the main fluctuation between starting waves, then keeps half of the residual. The [derivation](../derivation/method.md) explains that choice. |
| 20:20:06 | The freeze manifest recorded four files. These were the protocol, fitting script, numerical design and forecast. It did not freeze every helper script. |
| 20:22:13 | A [third-grid experiment on 16 old waves](../evidence/extension.log) finished. It began before the freeze. As documented in the work log, only timing and drift were monitored during design. The old-wave extension is excluded from the fit. |
| 20:22:34–20:39:26 | The first and last new simulation tables were written. The [original run log](../evidence/validation.log) starts with successful integrity checks of all four frozen files. The 80 new paired waves and 16 extra fine-grid evolutions used a new seed stream. |
| 20:39:35–20:40:45 | The [first complete analysis](outputs/11_main_analysis.txt), [matched subset check](outputs/12_matched.txt) and [clean analysis](outputs/13_validation_clean.txt) are preserved separately. The forecast won all 162 main comparisons. On 16 waves at 40,960 points it won only 6 of 17. We added the matched deletion counts on the two lower grids after seeing this diagnostic. |
| 20:40:54–20:40:55 | The [validation archive](../evidence/PC338_Validation_Package.zip) and standalone forecast were saved. |
| 20:50:48 | The local verification wrapper was saved. The contributor later ran it on a Mac. The exact run time is available from the original local run record if supplied. |
| 20:58:49 | The [post-verdict check](../evidence/reproduction_log.txt) finished. A re-estimation using the 64 pilot pairs regenerated the submitted bytes. |

## Information available when the prediction was built

We had read the public [review of issue 747](https://github.com/OpenRSI-Foundation/physics-commons/issues/747#issuecomment-7675960359), including its score, and reviewed the registered specification and scoring logic. The method uses our own pilot simulations. The previous entrant's parameters, official calibration values and official evaluation counts did not enter fitting or model selection.

After the forecast and independent validation were complete, the assistant accessed the registered replay files to check their integrity for verification. The scoring run took place on the contributor's Mac. The [work log](../log.md) records the sequence. The forecast stayed fixed. We exclude restricted files and their contents, personal paths, credentials and unrelated discussions from this reconstruction.

The freeze covers the four named files only. For example, helper files common.py and prediction.py have later modification times. The rebuild checks that the archived computation recovers the forecast. The records do not establish a complete history of access, supply an external timestamp certificate or prove priority. The scientific claim concerns the finite-distance benchmark only.

## How to verify the records

Run from the repository root. The first two commands use the Python standard library.

```sh
python3 -I trace/check_evidence.py
python3 -I reproduce.py --check-only
```

The following commands regenerate the forecast and recompute the independent scores in a clean Python 3.12 environment. The second command records its own new timestamps. It does not overwrite the preserved verification log.

```sh
python3 -m pip install -r requirements.txt
python3 -I trace/run_audit.py > fresh_audit.jsonl
```

The [README](../README.md) describes how an authorized reviewer can separately rerun the registered checker. The original forecast SHA-256 is

```text
47bdd3e1a0947c3cf294d1307197be337790322cd25a47d3729eca85e57bd6e5
```

## Optional local run record

Before publishing, the contributor can use the following command, substituting the original Mac result folder.

```sh
python3 -I trace/attach_mac.py /path/to/result_folder
```

It compares the two original files to the package, validates selected fields of the wrapper's run.json, and writes a new PC338_with_mac.zip next to the extracted repository. It includes the recorded start and end times, Python version, input and output hashes and exit status. The original folder, the other ZIP and the submission are left untouched. No network access, credentials or gated package files are needed. This optional record documents the checker execution alone.
