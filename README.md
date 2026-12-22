# CAD Workflows

A single-plugin GitHub marketplace for `design-to-manufacturing@cad-workflows`. The plugin contains the original agent instructions. The host supplies code execution, research, desktop interaction and authentication. PythonSCAD is external. This package adds no updater, hooks, account access or standalone integration.

## Prepare the source

Use the extracted contents as the repository root. Include the hidden `.agents/plugins/marketplace.json`. Its local source path resolves inside the same GitHub snapshot. Run `python3 verify.py` with Python 3.9+ before each release. With an existing Codex executable, run `python3 verify.py --codex /absolute/path/to/codex` for isolated catalog discovery. Neither check installs the plugin.

## Choose one distribution route

### Managed workspace with daily sync

1. A workspace admin with read access opens Admin → Plugins → Add → Import marketplace.
2. Set Source to the GitHub repository URL, leave Path empty, and enter the moving branch (main if applicable). A fixed commit freezes the import.
3. Complete GitHub authorization if required. Inspect Import results for the plugin and review workspace availability and installation policy. The workspace controls these settings independently from repository defaults.
4. Members open the workspace Plugins directory, find design-to-manufacturing and install if available. Start a new chat and check for the skill.
5. Open Admin → Plugins → Marketplaces → CAD Workflows to review the daily sync report. Use Sync now for an immediate request. Check individual results even if the overall sync completed. Keep the importing admin's GitHub connection active. Review every merge because new catalog entries can also be imported.

### Individual Codex Git marketplace

Replace OWNER/REPO and main as needed. Run only when ready to change the local installation. Use a trusted repository. A private source requires working Git read access.

```sh
codex plugin marketplace add OWNER/REPO --ref main
codex plugin marketplace list
codex plugin list --available --marketplace cad-workflows --json
codex plugin add design-to-manufacturing@cad-workflows
codex plugin list --marketplace cad-workflows --json
```

If codex is unavailable on PATH and the desktop bundle contains the CLI, substitute the full executable path for codex. Open a fresh session. To request a Git snapshot refresh later, run

```sh
codex plugin marketplace upgrade cad-workflows
codex plugin list --marketplace cad-workflows --json
```

Check the installed version separately from the available version. Reopen the desktop app and start a new session if stale. If still stale, check source access, branch, policy and version, then reinstall from the refreshed catalog if necessary. Local Git snapshot refresh has no guaranteed daily schedule here. A ZIP or static folder does not track GitHub.

## Verify a release

Record the installed version. Update the skill, bump version in plugins/design-to-manufacturing/plugin.json and run the checks. Merge to the tracked branch. To test automatic propagation, wait for the next scheduled workspace sync without manual refresh. Check the report, installed version and changed behavior in a fresh chat before declaring success. For an initial smoke test ask the skill to describe its workflow without creating files, uploading or ordering. Test voice routing separately. For rollback restore known-good source with a higher patch version.

Keep jobs and secrets outside this tree. Review code before trusting Python execution. Require authorization for uploads and explicit approval of final purchase terms.

[Package format and CLI](https://developers.openai.com/plugins/build/plugins) · [Workspace GitHub sync](https://learn.chatgpt.com/docs/enterprise/plugin-management)
