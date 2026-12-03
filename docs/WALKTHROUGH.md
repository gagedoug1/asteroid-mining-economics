# First-run walkthrough and reproducible example

## Offline example

```bash
python scripts/run_demo.py
```

This prints a fixed scenario summary and checks the hand-calculated water mass.
Its orbit is Ryugu-inspired (a=1.19 AU, e=.191, i=5.9°), not a live lookup or a
historical Hayabusa2 reconstruction. Compare with
[examples/ryugu_screening.json](../examples/ryugu_screening.json).

## Repeat the logic in the app

1. Start the app and enter `162173 Ryugu`. Run once to establish the C-type view.
2. Select current cost scenario, solar-electric propulsion, cislunar product
   delivery and standard landing/mining. Open advanced assumptions.
3. Set feed 2,000,000 kg, mining rate 2,000 kg/day, water 7.5%, liberation 70%,
   vapor capture 75%, uptime 95%, discount 10% and no water-to-fuel allocation.
4. Leave extra stage yields at 100%, capacities blank and logistics neutral.
   Do not add a separate refinery. Leave optional extraction energy unspecified.
5. Rerun. Water collected before extra losses should be **74,812.5 kg**:
   `2,000,000 × .075 × .70 × .75 × .95`.
6. The lunar-orbit scenario price begins at $12,000/kg × .5 competition factor,
   subject to assumed market saturation. That is a modeling assumption, not a
   buyer quote. Do not treat a favorable price assumption as validated demand.
7. Read the cargo-tug power/time warning. The modeled transfer duration and
   fixed power may be incompatible. A financial result is conditional arithmetic.

The live orbit/workbook environment may differ slightly from the offline example.
Use the explicit fixed inputs if you need an exact reproducibility check.

## One-at-a-time checks

| Change | Expected direction / reason |
| --- | --- |
| Water 7.5% → 3% | Less contained/collected water, unless another cap already dominates |
| Liberation 70% → 35% | Half optical collection before downstream caps |
| Mining rate 2,000 → 1,000 kg/day | Doubled mining time, same fixed-feed potential output absent other constraints |
| Hydrated minerals alone | No change to water economics: descriptive field |
| Additional processing-stage yield 1 → .5 | Extra downstream loss; may be masked by an already tighter capacity |
| Stage capacity blank → 0 | No saleable chain output |
| Process success 1 → .5 | Lower risk-adjusted NPV, not nominal NPV |
| Terminal value 0 → positive | Higher terminal-inclusive NPV; product sales do not change |
| Return architecture → Earth raw | No space-market water value; not a reason to invent Earth water demand |
| Ceres Isp 900 → 390 | Larger ideal mass ratio at the same delta-v; no central Mission change |

Rerun the main mission after each main-input edit. Return to neutral defaults
between checks, record your inputs and do not mistake a nonbinding control for
a disconnected control.

## What to save for a credible comparison

Record the code commit, dependency set, target/orbit basis, workbook presence,
all resource and market assumptions, architecture, cost scenario, warning state
and sales timing. Download CSV and annotate the run. The repository's generated
`results/` folder is ignored so that private/temporary runs do not become default
public claims. Curated examples belong in `examples/` with an explicit input basis.

For a presentation, show a conservative and optimistic scenario plus the reasons
they differ. Do not use an extreme $20/kg launch case as the default forecast.
