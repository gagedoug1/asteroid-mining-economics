# Explain the project accurately

## A short introduction

“I built a Python/Streamlit scenario model to explore the economic constraints
on asteroid resources. It connects simplified mission and propulsion assumptions
to recoverable water or metals, transport costs, market absorption and discounted
cash flow. The goal is to show which assumptions drive the result—not to claim
that asteroid mining is already profitable.”

## What you should be able to explain without reading code

1. **Why water and metals differ.** Water is destination-dependent and could be
   used in space; metals usually rely on Earth-return sales and a limited market.
   Neither destination demand nor grade is automatically known from taxonomy.
2. **Why low launch cost is insufficient.** Mining/processing hardware, propellant,
   transport, reliability, time and the buyer still matter. Lower launch price
   does not remove the mass/power problem of moving cargo.
3. **Why ore mass is not product mass.** Water fraction, release, capture, uptime,
   downstream processing, transfer losses and fuel allocation all reduce offered output.
4. **Why nominal profit differs from NPV.** A dollar received after years is
   discounted; costs are currently upfront. Explain the T+1 first-sales convention
   and the separate terminal asset value.
5. **Why a market limit matters.** Returning a material fraction of terrestrial
   PGM demand can lower realized price; the app uses scenarios, not fitted elasticities.
6. **Why a favorable NPV may be physically invalid.** The assumed dry mass,
   propulsion power and trip time may not close. An ideal power check can reject
   a case, but cannot certify one.
7. **Why tool pages can disagree.** Discover, Compare and legacy plots do not
   all use the same architecture/settings. Compare like-for-like or state the difference.
8. **What Ceres does.** It is a separate ideal rocket/process sensitivity—not a
   fully designed mine and not a central-case profitability boost.
9. **What uncertainty sampling does.** It illustrates shared composition priors;
   it is not a calibrated water assay or NPV Monte Carlo.
10. **What remains to improve.** Unify helper architecture propagation, explicit
    provenance, trajectory/power sizing, measured scale-up and paying-demand evidence.

## If asked about development or AI

Be candid about AI-assisted coding. You can explain that development involved
iterative implementation, checking equations and units, reviewing assumptions,
manual UI testing and regression checks. Do not imply that all code was written
unaided or that an AI summary independently validates your results. The important
skill is knowing what the model does, which assumptions are defensible, where it
can mislead and how you would test or improve it.

## A demonstration sequence

Show the fixed water mass check; lower a recovery factor; explain discounting;
switch from space delivery to Earth return; show the electric power warning;
then contrast a conservative and optimistic price/launch scenario. Explain why
the result changes before showing more charts. Use the [walkthrough](WALKTHROUGH.md)
and [calculation reference](CALCULATIONS.md) to rehearse.

Avoid memorizing a long list of sliders. Be able to tell a coherent chain:
**target evidence → assumed architecture → recoverable output → delivered market
value → timed cash flows → limitations**.
