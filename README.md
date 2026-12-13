# PC-338 · Predicting extreme light intensities in a nonlinear fiber

**The registered checker returned level A, milestone L3 and a score of −18,306** for [one fixed four-exponential forecast](submission/forecast.json). The published Bessel reference scores zero. This was a local run by Yaozhong Shi. Independent confirmation by Physics Commons is pending.

The result addresses the finite-distance prediction test in [Physics Commons PC-338](https://openrsi.foundation/openrsi-physics/#commons/p/PC-338). The forecast estimates the chance that the light at one point exceeds a specified multiple of its mean intensity. The calculation concerns simulated propagation over distances 20–40. Stationary behavior, the continuum limit and laboratory validation remain open.

## Research record for review

The [reconstructed workflow](trace/reconstructed_workflow.md) connects the two original archives to 14 preserved command outputs, the forecast freeze and the contributor's local checker verdict. The original session export was unavailable. The [verification log](trace/verify_log.jsonl) is a later run with its own timestamps. The organizers have not yet assessed the sufficiency of this reconstruction.

## What the score means

The registered checker takes the largest excess weighted Brier loss across both resolutions, intermediate mixtures of their observed rates, and all full and single-launch-deletion samples. It multiplies by a trillion and rounds upward. A score of −18,306 means that even in the worst comparison the weighted loss decreased by at least 0.000000018306. This is an absolute loss difference. The score does not imply a percentage improvement or a win at every threshold.

The checker returned a single rounded value at each threshold. All five were present in the archived design before evaluation.

| Threshold relative to mean | Bessel probability, parts per billion | Forecast, parts per billion | Change |
|---:|---:|---:|---:|
| 8 | 11,070,734 | 11,045,437 | −25,297 |
| 12 | 3,400,027 | 3,433,516 | +33,489 |
| 16 | 1,242,954 | 1,255,273 | +12,319 |
| 20 | 508,935 | 500,202 | −8,733 |
| 24 | 226,084 | 212,781 | −13,303 |

See [the checker output](check_output.txt) and the [work log](log.md) for provenance. We claim an improvement over the registered Bessel reference. We make no claim of optimality, priority or a higher ranking than other entries.

## How we obtained the forecast

1. We used the 64 pairs of simulated waves from our earlier pilot as development data. We estimated how much the initial wave affects the tail and subtracted that fluctuation using a centering term calculated from the known phase distribution.
2. We measured how the five frequencies shifted between numerical grids. We also estimated the main direction of variation between starting waves. In the weighted geometry of the score, we removed both directions from the estimated change relative to Bessel.
3. We kept half of what remained. If anywhere from none to all of that signal carries over, this choice minimizes the worst penalty relative to knowing how much transfers. The range is a modeling assumption.
4. We used a single mixture of four exponential laws to reproduce the five probabilities. The rational weights preserve total mass and mean intensity exactly. The second intensity moment is four to numerical precision.

This is a simulation-based prediction with an analytical robustness argument. The projection protects against shifts in the two estimated directions before rounding. New errors in other directions can still affect the prediction. See [the derivation](derivation/method.md), [launch calculation](derivation/launch_appendix.md), [fit](derivation/fit.py) and [prospective protocol](derivation/design.md).

## Evidence independent of the registered checker

We froze the forecast before running 80 fresh starting waves, each on both main grids. Each row below uses the full set of waves and every possible single omission. The two main rows share the same 80 waves. The last row is a separate resolution diagnostic.

| Grid points | Starting waves | Mean scaled loss difference | Worst score | Comparisons favoring forecast |
|---:|---:|---:|---:|---:|
| 24,576 | 80 | −16,603 | −15,000 | 81 / 81 |
| 32,768 | 80 | −21,115 | −19,561 | 81 / 81 |
| 40,960 | 16 | +72 | +5,044 | 6 / 17 |

The gain was small. On the two main grids it reduced average loss by 0.53 and 0.71 parts per million relative to Bessel. Across 50,000 paired resamples the middle 95% of the worst scores ran from about −27,043 to +26. The forecast passed 97.492% of resamples. This describes sensitivity to the 80 waves.

The finest grid did not show a clear benefit. On its 16 matched waves the first two grids gave 17 wins out of 17 each. From 32,768 to 40,960 points, the mean difference shifted by +6,566 with a paired 95% interval from −10,953 to +24,085. Both spatial and time resolution changed. The [original validation report](evidence/PC338_Fresh_Validation.pdf) documents this result before the official check.

## Reproduce the results

**Verify the forecast and recorded verdict offline.** From this directory, run

```sh
python3 -I reproduce.py --check-only
```

This uses only the Python standard library. It verifies the pre-check files, computes the five probabilities again with 80-digit decimal arithmetic and compares them with the verdict. Only the organizer's checker can recompute the registered score from its replay.

**Rebuild the prediction independently of the evaluation files.** We used Linux and Python 3.12. In a clean environment, run

```sh
python3 -m pip install -r requirements.txt
python3 -I reproduce.py
```

The script copies three scripts from [the derivation](derivation/) and 128 tables from the [first pilot archive](evidence/PC338_Research_Package.zip) into a new temporary directory. It recomputes the launch integral, then fits the distribution in the absence of a saved forecast. Only after generating the bytes does it read the submission, verdict and [second archive](evidence/PC338_Validation_Package.zip). In our [reproduction run](evidence/reproduction_log.txt) the bytes agreed exactly. The script also checks that all 128 tables agree across the two studies and repeats the validation scores with two separate implementations. Numerical builds may differ below the score precision. The submitted forecast is fixed.

To rerun the independent simulations, unpack the second archive and follow its README in a separate directory. That archive contains the FFTW-based C solver, all launch summaries, numerical diagnostics and the original freeze record. Relative paths in the derivation refer to that unpacked directory. Both archived studies predate our run of the registered checker. Statements in those archives about its status refer to that time.

**Repeat the registered evaluation.** Obtain the [authorized task package](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/c8eaa2a1b604f4106a012d66f660644cbb6a8568/tasks/PC-000338) separately. Set `PC338` to its task directory. Run from the repository root with the unmodified verifier.

```sh
python3 -I "$PC338/tests/verifier/check.py" "$PWD/submission" > rerun.txt
tail -1 rerun.txt
```

Only `submission/forecast.json` belongs in the checker input directory. Do not overwrite the historical output. This repository contains our independent simulations and the local verdict. The organizer's verifier and replay files are excluded.

## Sources and attribution

- [Physics Commons PC-338](https://openrsi.foundation/openrsi-physics/#commons/p/PC-338) and [the registered verifier](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/c8eaa2a1b604f4106a012d66f660644cbb6a8568/tasks/PC-000338/tests/verifier) define the computational milestone.
- [Review of issue 747](https://github.com/OpenRSI-Foundation/physics-commons/issues/747#issuecomment-7675960359) motivated the separation of development and evaluation.
- [Agafontsev, Randoux and Suret](https://arxiv.org/abs/2003.03218) give the Bessel reference and numerical context. [Congy and El](https://arxiv.org/abs/2605.06306v2) motivate the conditional exponential law. [Congy et al.](https://arxiv.org/html/2307.08884v2) discuss kurtosis.
- [Alejo, Fanelli and Muñoz](https://arxiv.org/abs/2008.11590) provide the higher conservation law used in the numerical checks. Additional sources on phasor sums and special functions appear in the [appendix](derivation/launch_appendix.md#sources).

Yaozhong Shi, California Institute of Technology, directed this investigation and ran the registered verification. Codex assisted with the derivation, software, simulations, analysis and documentation. Follow the [Physics Commons terms](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks) for the task, solutions and trajectories. Do not use these materials for model training or fine-tuning.
