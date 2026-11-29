# COLIBRI SafeStart

A lightweight, recovery-first starter kit for personal Google Colab and Python projects.

COLIBRI SafeStart helps you create a predictable project workspace with:
- Google Drive mounting in Colab
- a standard folder layout
- a project manifest
- timestamped logging
- checkpoint and backup helpers
- SHA-256 integrity verification
- safe shutdown guidance

## Status

Early prototype. Review the notebook and configure paths before using it with important data. This project does not guarantee recovery; keep independent backups.

## Quick start

1. Open `notebooks/COLIBRI_SafeStart.ipynb` in Google Colab.
2. Run the setup cell and authorize Google Drive access.
3. Set your project name and root folder.
4. Run the integrity and backup cells as needed.

For local Python use, copy `src/colibri_safestart.py` into your project.

## Design principles

- Personal projects first; no server, SaaS, or multi-user services.
- Minimal dependencies: Python standard library only outside Colab.
- Explicit paths and visible logs.
- No automatic deletion of source data.
- Backups are copies, not synchronization.

## Safety notes

- Never store API keys, passwords, tokens, or private credentials in the manifest or notebook.
- Verify the destination and available Drive storage before large backups.
- Test restore procedures with sample files before relying on backups.
- Google Drive authorization is performed by Google Colab; this project does not collect credentials.

## License

MIT. See [LICENSE](LICENSE).
