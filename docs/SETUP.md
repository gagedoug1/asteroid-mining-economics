# Setup and daily use

## 1. Folder and environment

Extract the release into a new folder named `asteroid-mining-economics`. Keep the
five application files at its root: `app.py`, `asteroid_main_driver.py`,
`research_updates.py`, `research_controls.py`, and `presentation.py`.
Do not replace the working folder with a mixture of older numbered downloads.
Keep an untouched backup of your currently working copy.

Use Python 3.12 for the reviewed environment. On macOS, install Python if necessary,
then open Terminal. Type `cd ` (including the space), drag the project folder from
Finder into Terminal, and press Return. Confirm that `pwd` is the intended folder.

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-reviewed.txt
```

`requirements-reviewed.txt` records the reviewed direct dependency versions.
`requirements.txt` is the original broad-minimum list, retained unchanged; its old
minimum Streamlit version should not be interpreted as the oldest tested release.
The current app uses newer layout/testing APIs. A direct-version snapshot is not
a complete dependency lock and can still need platform-specific maintenance.

On Windows use `py -3.12 -m venv .venv` and `.venv\Scripts\Activate.ps1` instead.
Use the activated environment's `python` for subsequent commands.

## 2. Start, stop and reopen

```bash
python -m streamlit run app.py
```

Open the local URL printed by Streamlit, normally `http://localhost:8501`.
Keep Terminal open while using the app. Stop it with Control-C. Next time:

```bash
source .venv/bin/activate
python -m streamlit run app.py
```

Run commands from the repository root. Several helpers use relative paths for
`results/` and optional workbooks. Do not run `python app.py` as a substitute for
the Streamlit command. Executing `python asteroid_main_driver.py` prints legacy
example commands; it does not start the web application.

## 3. Credentials: optional, not deleted functionality

You do not need to remove JPL or OpenAI integration to publish the source. You
must remove **credentials from published files**, not remove API-capable code.

JPL SBDB lookup/population requests use public `ssd-api.jpl.nasa.gov` endpoints.
This version does not attach `NASA_API_KEY` to those requests. Its `DEMO_KEY`
environment default is a compatibility variable, not an authentication requirement.

OpenAI explanations are optional. To use them locally:

```bash
cp .env.example .env
```

Open `.env` in a text editor and put your own key after `OPENAI_API_KEY=`. Leave
`.env.example` unchanged. The driver reads the environment and optionally calls
`load_dotenv()`. Restart Streamlit after credential changes because the client is
initialized when the module is imported.

The source currently requests `gpt-4o-mini` through the OpenAI client. Availability
depends on the installed SDK, account/model access and service status. This is a
record of the code, not a guarantee of a model's future availability. No key means
the economic calculations still run, while AI explanations report unavailable.
An AI summary is generated prose from supplied outputs, not a second calculation
engine, independent scientific validation or live research retrieval.

The API is a separate service and may charge for calls. This version has no public
visitor quota/authentication layer, and reruns can regenerate AI explanations.
Keep AI disabled for the first public deployment; see [Security](../SECURITY.md).

## 4. Optional input spreadsheets

With no workbook present, `load_asteroid_inputs()` supplies a portable built-in
baseline. You do not have to upload an old workbook to make the repository work.

If present, the loader checks these exact names first in the working directory,
then alongside the driver:

| Classes | Filename |
| --- | --- |
| M, S, X | `This.xlsx` |
| C | `ryugu_inputs.xlsx` |

The files need a parameter column and a value column. The simplest headers are
`Parameter` and `Value`. Multiple workbook sheets are concatenated; duplicate
parameter names can be ambiguous because the first match wins. Avoid duplicates.

[data/input_template.csv](../data/input_template.csv) is a human-readable template,
**not an automatically loaded input**. For an intentional local workbook:

```bash
python -c 'import pandas as pd; pd.read_csv("data/input_template.csv").to_excel("ryugu_inputs.xlsx", index=False)'
```

Use `This.xlsx` instead for metal inputs. The template is a scenario, not a measured
target composition. Target-specific or class-based grade overrides in the loader
can replace its PGM grade before the Mission UI applies a later custom override.
Both workbook names are ignored by Git by default; inspect rights/private content
before intentionally publishing any workbook in a future change.

Units matter: scheduled feed is **kg**, mining rate kg/day, water abundance is
percentage points (7.5 means 7.5%), and yields/discount inputs should use fractions
(.70 and .10). Some legacy code converts values above 1 to percentages; avoid
ambiguous inputs such as `1` when you mean 1%.

## 5. Verify before using results

```bash
python scripts/check_release.py
python -m unittest discover -s tests -v
python scripts/run_demo.py
```

Then follow the [walkthrough](WALKTHROUGH.md). The offline demo uses fixed,
Ryugu-inspired inputs and makes no live JPL/OpenAI request. A returned result
does not by itself prove a successful live lookup because the single-object
lookup has fallbacks; see [Known limitations](KNOWN_LIMITATIONS.md).

## Troubleshooting

| Symptom | Check |
| --- | --- |
| `python`/`streamlit` not found | Activate the environment; use `python -m streamlit` |
| `ModuleNotFoundError` | Install dependencies into the same interpreter shown by `python -m pip --version` |
| Cannot import a helper | All five `.py` files must be together with their exact unnumbered names |
| Layout/width/testing API error | Do not assume the old minimum version is supported; use the reviewed dependency set |
| Port already in use | Stop the old process or use `--server.port 8502` |
| C-type controls missing on first load | Run the target once to establish its resource class, then review advanced controls and rerun |
| Values did not update | Click Run mission analysis; check the active saved-result label, not only edited widgets |
| Zero Earth-water revenue | Intentional: Earth-return water is not assigned a space-market selling price |
| `inf`/no break-even | Usually zero sale value or no positive unit economics, not a requirement to make up a price |
| Power/time error warning | A physical inconsistency warning, not an app installation error; do not ignore it because NPV is positive |
| Flat sensitivity surface | The varied input may be irrelevant, capacity-limited or on a helper path with `return_architecture='none'` |
| ROI surface fails | Known legacy key mismatch; use `NPV_net` or `Total_cost` until fixed |
| JPL timeout/empty population | Check connection, query filters and API status; widen filters carefully; do not relabel fallbacks as live data |
| AI unavailable | Optional key/account/network/SDK issue; inspect without posting your key |
| Different result on another machine | Compare workbooks, exact names, data retrieval, dependency versions and all input assumptions |

Do not upload tracebacks containing private paths, credentials or proprietary inputs
without checking them. Generated files belong in `results/`, not in the source tree.
