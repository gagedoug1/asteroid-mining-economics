# Publish this project to GitHub — exact first-time steps

This guide assumes macOS and a **fresh extracted release folder**, not your old
working folder. Nothing in the package has created a remote repository yet.
The easiest route is one local commit followed by GitHub Desktop publishing.

If you do not already have an account, create one at `https://github.com/signup`
and verify your email. Choose a username you are comfortable putting on a resume.
Use your existing account if you have one; you do not need a second account for
this project. A repository is the project folder plus its change history; a
commit is a saved checkpoint; a push uploads commits to the remote repository.
`README.md` becomes the project's front page.

## What goes where

| Location | Contents |
| --- | --- |
| Repository root | Five application `.py` files, README, requirements, CHANGELOG, citation, security/contribution notes and source manifest |
| Root hidden files | `.gitignore` and blank `.env.example`; never your real `.env` |
| `docs/` | Feature, equation, evidence, limitation, setup and publishing guides |
| `scripts/` | Offline demo and limited release checker |
| `examples/` | Fixed scenario output with its stated input basis |
| `data/` | Public CSV input template, not private spreadsheets |
| `tests/` | Existing offline calculation and presentation tests |
| `.github/workflows/` | The supplied GitHub Actions test workflow |
| Local only | `.venv/`, real `.env`, optional workbooks and generated `results/` |

Upload the extracted contents, not just the ZIP and not an extra nested folder
that puts `app.py` below a second project directory.

## A. Prepare the folder

1. Download/extract the release. The folder should be named `asteroid-mining-economics`.
2. Keep its contents together. `README.md` and the five Python files belong
   directly at the repository root, not inside another nested project folder.
3. Do not copy your old `.env`, workbooks, virtual environment, generated results
   or private recruiting documents into this new folder.
4. In Finder press Command-Shift-period to reveal hidden files. You should see
   `.gitignore`, `.env.example` and `.github/`. These are intentional public files;
   `.env` with a real key is not.
5. Open Terminal, type `cd `, drag this folder into Terminal and press Return.
   Run `pwd` and `ls` to confirm the right location.
6. Follow [SETUP.md](SETUP.md), test the app, then run:

```bash
python scripts/check_release.py
python -m unittest discover -s tests -v
python scripts/run_demo.py
```

Do not publish with a failed check you do not understand. Read the documented
beta limitations. Keep AI disabled for the first public demo.

## B. Make the first local Git commit

Install/sign in to [GitHub Desktop](https://desktop.github.com/). Check that
`git --version` works in Terminal; macOS may prompt to install command-line tools.
Stay inside the fresh project folder for the following commands.

```bash
git init -b main
git status --short --ignored
```

If this is unexpectedly an existing repository or branch, stop and inspect it
instead of resetting history or deleting remotes. Do not run these commands in
your Desktop, home directory or old project collection.

For a new repository, stage only the release files:

```bash
git add README.md CHANGELOG.md CITATION.cff SECURITY.md CONTRIBUTING.md .gitignore .env.example requirements.txt requirements-reviewed.txt SOURCE_MANIFEST.json app.py asteroid_main_driver.py research_updates.py research_controls.py presentation.py docs scripts examples data tests .github
git diff --cached --name-only
git diff --cached --stat
```

Check that `.env`, `.venv/`, `results/`, `This.xlsx`, `ryugu_inputs.xlsx`, API
credentials and old screenshots are not staged. `.env.example` is safe only
because its real-key field is blank. Git ignore rules do not remove previously
tracked secrets; this is why the guide starts from a fresh folder.

Commit:

```bash
git commit -m "Prepare documented asteroid-economics research beta"
```

If Git asks for identity, configure it **for this repository**, not necessarily
all projects. Replace the email placeholder with the actual GitHub no-reply
address from your account's email settings, or an address you intend to expose:

```bash
git config user.name "Gage Douglas"
git config user.email "YOUR_GITHUB_NOREPLY_EMAIL"
git commit -m "Prepare documented asteroid-economics research beta"
```

Do not literally use the placeholder as your email.

## C. Publish with GitHub Desktop

1. In Desktop: **File → Add Local Repository**.
2. Choose this `asteroid-mining-economics` folder and click **Add Repository**.
   The existing local commit should appear in History; no changes is normal.
3. Click **Publish repository**.
4. Name: `asteroid-mining-economics`.
5. Description: `Python/Streamlit scenario model for asteroid-resource economics, mission architecture, recovery assumptions and market sensitivity.`
6. Publish to your personal account, not an organization you do not represent.
7. Leave **Keep this code private** selected for the first review; click **Publish Repository**.
8. Use **View on GitHub**. Confirm that README renders below the root file list,
   the `docs/` links work, and all five Python files are visible at root.

Desktop's official workflows:
[add local repository](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-a-repository-from-your-local-computer-to-github-desktop)
and [publish an existing project](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop).

## D. Inspect and make public deliberately

1. Open **Actions** and inspect the `Release checks` workflow. It should install
   Python/dependencies, validate the package, run tests and run the offline demo.
   The workflow is supplied, not already verified on your GitHub account.
2. Check README/links/source catalogue and the known-limitations page.
3. Choose your licensing approach. A license file was deliberately not selected
   on your behalf. If you want open-source reuse, choose a suitable license and
   add it as `LICENSE`; update README/CITATION accordingly. Start with GitHub's
   [licensing guide](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).
4. Review staged/current files and history for credentials/private data. If a
   secret escaped, revoke it first; a normal deletion commit is not sufficient.
5. When ready, use repository **Settings → General → Danger Zone → Change
   repository visibility** and follow GitHub's confirmation. This is a conscious
   public-sharing action, not something this package has performed.

In the repository's About panel, use the description above and optional topics:
`asteroid-mining`, `space-economics`, `isru`, `python`, `streamlit`, `scenario-analysis`.
Do not add “NASA validated” or imply official affiliation. Add a live website URL
only after a real deployment exists and works. No placeholder website is needed.

## E. Optional first beta release

After checks pass, add the actual repository URL/release date to citation metadata
and convert CHANGELOG's proposed candidate into a dated entry in a new commit.
If application code changed, update the source manifest and rerun all checks.

On GitHub: **Releases → Draft a new release**. Create tag `v0.1.0-beta.1` targeting
`main`. Title: `Initial documented research beta`. Describe the scenario nature,
features, tested environment and known limitations. Mark **This is a pre-release**.
GitHub provides source archives automatically; do not attach an archive containing
your `.env` or environment. An optional clean release ZIP is an asset, not a
substitute for uploading source files into the repository.

[Official release instructions](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository).

## F. Optional live app — separate from publishing code

A GitHub repository stores source. GitHub Pages is not a Python/Streamlit server.
You can publish the repository first without hosting a live app.

For Streamlit Community Cloud, use [Create app / deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app):
select this repository, branch `main`, entrypoint `app.py`, and Python 3.12 when
available. The preserved `requirements.txt` is the automatic dependency entrypoint;
for controlled hosting, deliberately replace its broad versions with the reviewed
set in a separate commit after testing that environment. Do not change Python
source merely to deploy it.

Start with no OpenAI secret. If you later enable it, use the host's
[secret manager](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management),
not a Git-tracked `.env` or `secrets.toml`. Root-level `OPENAI_API_KEY` must be
available as an environment variable to this driver. Verify the provider's current
behavior. There is no visitor quota/authentication layer: keeping the key secret
does not by itself protect against public usage costs. Validate the public app's
JPL access, file permissions, output behavior and account limits before sharing widely.

## G. Update later

Edit locally, run checks/tests, review the Desktop diff, write a meaningful commit,
then **Push origin**. Commit changed source plus its manifest deliberately. Update
the docs when behavior/evidence changes. Do not upload repeated `app(6).py` files;
version control should track `app.py` over time.

### Alternative: browser-created remote + terminal push

If you do not use Desktop, create an empty repository at `https://github.com/new`.
Do not initialize another README/license/gitignore because this folder already
contains the intended files. After the local commit, copy GitHub's actual HTTPS
repository URL and use:

```bash
git remote add origin https://github.com/YOUR_USERNAME/asteroid-mining-economics.git
git push -u origin main
```

Replace `YOUR_USERNAME`; authenticate through a supported GitHub method, not a
key embedded in the URL. If `origin` already exists, inspect it rather than blindly
overwriting it or force-pushing. Desktop is preferable for a first-time workflow.
