# Source catalogue

This table reproduces the source registry shipped in `asteroid_main_driver.py`. The evidence labels are recorded metadata, not a blanket verification of every full paper or every coefficient. Read [Evidence and assumptions](EVIDENCE_AND_ASSUMPTIONS.md).

| Registry key | Reference | Recorded type | Intended use |
| --- | --- | --- | --- |
| `nasa_propulsion_survey` | [NASA State of the Art: In-Space Propulsion](https://www.nasa.gov/smallsat-institute/sst-soa/in-space_propulsion/) | Primary technical source | Chemical/electric propulsion roles and performance ranges |
| `nasa_psyche_spacecraft` | [NASA Psyche Spacecraft](https://science.nasa.gov/mission/psyche/spacecraft/) | Primary mission source | Flight Hall-thruster, power, xenon, mass, and thrust benchmark |
| `nasa_arm_return` | [NASA Asteroid Retrieval Mission Concept](https://ntrs.nasa.gov/citations/20130013170) | Primary NASA technical report | 40 kW-class SEP and bulk asteroid return to cislunar space |
| `nasa_arm_isp` | [Enhanced Gravity Tractor Derived from ARM](https://ntrs.nasa.gov/citations/20170005468) | Primary NASA technical report | 40 kW SEP reference architecture at 2,600 s specific impulse |
| `nasa_next` | [Performance Evaluation of the Prototype NEXT Ion Thruster](https://ntrs.nasa.gov/citations/20080012739) | Primary NASA technical report | High-Isp ion propulsion sensitivity bound |
| `nasa_water_depot` | [In-Space Propellant Production Using Water](https://ntrs.nasa.gov/citations/20120015764) | Primary NASA technical report | Water electrolysis and orbital depot architecture |
| `nasa_cryogenic_management` | [NASA Cryogenic Fluid Management](https://www.nasa.gov/space-technology-mission-directorate/tdm/cryogenic-fluid-management-cfm/) | Primary NASA program source | Long-duration storage and transfer limitations for LOX/LH2 |
| `nasa_sample_return_entry` | [OSIRIS-REx Mission Press Kit](https://www.nasa.gov/wp-content/uploads/2016/06/osiris-rex_press_kit_0.pdf) | Primary NASA mission source | 12.2 km/s Earth sample-return entry benchmark |
| `jpl_sbdb` | [JPL Small-Body Database API](https://ssd-api.jpl.nasa.gov/doc/sbdb.html) | Primary database | Single-asteroid orbital and physical parameter lookup |
| `jpl_sbdb_query` | [JPL Small-Body Database Query API](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html) | Primary database | Live population search and Discover-page orbital/physical records |
| `jpl_size_estimator` | [NASA/JPL CNEOS Asteroid Size Estimator](https://cneos.jpl.nasa.gov/tools/ast_size_est.html) | Primary method source | Diameter estimates from JPL absolute magnitude H and observed/assumed albedo |
| `spacex_rideshare` | [SpaceX Smallsat Rideshare Program](https://www.spacex.com/rideshare/) | Provider source | Current launch-price benchmark |
| `pnas_launch_learning` | [From Sputnik to Starship: Estimating the experience curve of space launch technology](https://doi.org/10.1093/pnasnexus/pgag217) | Peer-reviewed economic study | 2030 and 2040 industry launch-cost sensitivity scenarios |
| `wpic_q2_2026` | [WPIC Platinum Quarterly Q2 2026](https://platinuminvestment.com/files/354715/WPIC_Platinum_Quarterly_Q2_2026.pdf) | Industry market report; data prepared by Metals Focus | 2026 platinum demand, supply, and market-absorption benchmark |
| `reuters_platinum_2026` | [Reuters precious-metals market update, 21 September 2026](https://www.reuters.com/world/india/gold-eases-firmer-dollar-profit-taking-mideast-conflict-focus-2026-09-21/) | Market reporting | September 2026 platinum spot-price reference |
| `ispace_lunar_capacity` | [ispace purchase of 500 kg lunar capacity on Starship](https://www.reuters.com/science/with-spacex-starship-japans-ispace-provides-ride-share-moon-2026-07-08/) | Reported commercial agreement | $100,000/kg upper imported-cargo benchmark for the lunar surface |
| `dorrington_olsen_bemr` | [Parametric economic modelling of asteroid mining architectures](https://doi.org/10.1016/j.actaastro.2025.11.006) | Peer-reviewed parametric study | Break-even mass ratio and architecture-specific delta-v screening |
| `nasa_bennu_water` | [NASA Bennu samples reveal complex origins and dramatic transformation](https://science.nasa.gov/missions/osiris-rex/nasas-bennu-samples-reveal-complex-origins-dramatic-transformation/) | Primary mission summary | Hydrated-mineral interpretation for returned Bennu material |
| `bennu_mineralogy` | [Mineralogy of returned Bennu samples](https://www.nature.com/articles/s41561-025-01741-0) | Peer-reviewed returned-sample study | Returned-sample mineralogy; distinguishes hydrated minerals from water mass |
| `optical_mining_2025` | [Optical mining of carbonaceous chondrite simulants](https://doi.org/10.1016/j.actaastro.2025.04.033) | Peer-reviewed simulant experiment | Liberation, vapor capture, uptime, contamination, and yield uncertainty |
| `argo_ispace_2026` | [Argo Space and ispace U.S. lunar delivery contract](https://www.ispace-inc.com/2026/09/17/argo-space-and-ispace-u-s-head-to-the-moon-with-finalized-contract-for-lunar-satellite-delivery-mission-2-5/) | Company contract announcement | Water-compatible refuellable transport and emerging cislunar demand signal |
| `project_ceres` | [Project CERES (September 30, 2026)](https://arxiv.org/abs/2609.40011) | Concept preprint | Ceres-only benchmark and thermal propellant scenarios |
| `bioasteroid` | [ISS microbial biomining (January 30, 2026)](https://www.nature.com/articles/s41526-026-00567-3) | Peer-reviewed experiment | Element-specific leaching, not final metal yield |
| `microwave_water` | [Microwave water collection (January 2026; online April 22, 2025)](https://doi.org/10.1016/j.actaastro.2025.04.051) | Lunar icy-simulant experiment | Collection and energy per collected kg |
| `uk_isru` | [UK ISRU review (updated October 22, 2026)](https://www.gov.uk/government/publications/uk-in-situ-resource-utilisation-isru-technology-review/uk-isru-technology-review) | Technology review | Stage dependencies and scale readiness |
| `hopping` | [Ballistic rendezvous via hopping (IAC October 5–9, 2026)](https://hdl.handle.net/11583/3015921) | Conference simulation abstract | Terminal guidance requirement; no measured capture probability |
| `bennu_family` | [Bennu/CI isotopic affinity (September 23, 2026)](https://www.science.org/doi/10.1126/sciadv.aei9107) | Returned-sample research | Shared family uncertainty, not new extractable-water grade |
| `dcf_audit` | [Asteroid Mining and Capital Markets (October 12, 2026)](https://student-journals.ucl.ac.uk/UJE/article/id/2253/) | Illustrative economic analysis | Cash-flow timing audit, not calibration |

## Data endpoints and policy

- Single object: `https://ssd-api.jpl.nasa.gov/sbdb.api`; [JPL documentation](https://ssd-api.jpl.nasa.gov/doc/sbdb.html).
- Population query: `https://ssd-api.jpl.nasa.gov/sbdb_query.api`; [JPL documentation](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html).
- The application does not implement a Horizons trajectory solution simply because an orbit reference is listed.
- Use source dates and scope. Missing external retrieval is not filled by a newly measured grade; local fallbacks and assumptions must stay labeled.

## Provenance boundary

A linked NASA report may motivate an Isp or architecture class but does not validate the code’s CAPEX, dry mass, mining rate, lifetime, reliability or market demand. Returned-sample, simulant, ISS, review, preprint and company-announcement evidence are not interchangeable. Stored market references and historical readiness snapshots do not refresh automatically. No source PDFs are redistributed here.

