# PC-338 work log

13 December 2026. This summary joins the two study logs, the subsequent local check and the reproduction run. The study archives and their original logs remain unchanged.

## Before the final prediction

We inspected the task specification and checker logic and read the public [review of issue 747](https://github.com/OpenRSI-Foundation/physics-commons/issues/747#issuecomment-7675960359). We were aware of its reported score and the concern about evaluation-based fitting. We did not use the earlier entrant's fitted parameters or predictions to construct our law. The design therefore has prior exposure to the public discussion.

Our first pilot tested a finite-mode launch prediction and a correction based on the second intensity moment. Both failed the worst-case comparison. The moment correction won 125 of 130 comparisons but scored +39,530 in the worst case. The moment changed under grid refinement. We treated the 64 previously examined pairs as development data for the next method. See the [original pilot log](evidence/pilot_log.md).

## Freeze and evaluation on independent simulations

We estimated a change in shape from those 64 pairs, removing two directions and retaining half the projected departure. We recorded the [protocol](derivation/design.md) and fixed the forecast. The internal freeze record identifies the design, forecast, fit code and numerical target file. It has no independent timestamp certification.

```text
47bdd3e1a0947c3cf294d1307197be337790322cd25a47d3729eca85e57bd6e5  submission/forecast.json
```

We then ran 80 new launch pairs with separate random keys, plus the first 16 at a third resolution. The [original validation log](evidence/validation_log.md) describes choices and intermediate checks. The [execution log](evidence/validation.log) starts with the four successful freeze checks. The [extension log](evidence/extension.log) covers an earlier diagnostic on old development phases.

The worst two-grid score was −15,000 across 162 overlapping comparisons. The third-grid diagnostic had a worst score of +5,044. The matched deletion counts on the smaller grids were calculated after seeing that diagnostic. The distribution stayed unchanged. We retained both outcomes.

## Registered verification

The organizing dataset's calibration values and held-out replay counts did not enter the fit. After the forecast and the independent validation were complete, the assistant accessed the registered verifier and replay files for verification and checked their hashes. It did not complete an official scoring run in that environment. This distinction matters because access occurred before the human's Mac run, although after the forecast had been fixed.

Yaozhong Shi ran `python3 PC338_verify.py --download` locally. The wrapper checked the submission and four package file hashes, then called the unmodified registered verifier once with Python in isolated mode. The terminal reported a valid A-level L3 result, score and objective −18,306, and an improvement over the registered reference. All five forecast intervals were singletons. No forecast change or subsequent fit to the official results was made.

The [output file](check_output.txt) reproduces the one JSON line supplied by the submitter, including a final newline. Download progress, wrapper status messages and the personal directory path are excluded. The original Mac file was not directly available for byte comparison during preparation. The reproduction script can check it with `--check-only --mac` followed by the local result folder. The JSON line records a local run, with external review still outstanding.

## Post-verdict reproduction

We ran `python3 -I reproduce.py` in a fresh working directory. In the fit step the only simulation inputs were the original 64 development pairs. The rebuilt 477-byte file matched the frozen submission exactly. The script then checked the submitted probabilities, archives and validation scores. See [time-stamped commands and output](evidence/reproduction_log.txt). The timestamps belong to this later reproduction.

The work logs, integrity records and reproduction log document the analysis. They are not the original AI session export. We have supplied a [clearly labeled reconstruction](trace/reconstructed_workflow.md) and a [fresh execution log](trace/verify_log.jsonl) for the organizers to assess. If present, trace/mac_run.json adds allowlisted fields from the original local verification record after comparison of both files.
