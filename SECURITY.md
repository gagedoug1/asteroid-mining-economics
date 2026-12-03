# Security and credentials

Do not put API keys, authentication tokens, private contact information, private
spreadsheets or proprietary data in source files, issues, screenshots or examples.

- Keep optional credentials in local `.env` or your hosting provider's secret store.
- `.env.example` must remain blank for real credentials.
- Never commit `.streamlit/secrets.toml` or a virtual environment.
- The JPL SBDB requests in this version do not require the stored NASA key variable.
- AI explanations may run again on Streamlit reruns. An exposed public app using
  your server-side OpenAI key could create unexpected charges, even without revealing
  the key to visitors. There is no user authentication, quota or rate-limiting layer.
- Public hosting should initially leave AI disabled. This repository is not a
  hardened multi-user service; generated output filenames can be shared across sessions.

If a real credential has ever been committed, revoke/rotate it with its provider.
Deleting the current file is not enough to remove it from Git history. Do not post
the credential in a public issue while asking for help.

The release checker is a limited aid, not a comprehensive security audit. Review
the staged files and Git history yourself before making the repository public.
