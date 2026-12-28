# Install Gluely GTM

For one account across projects, see the [native commands](README.md#install). For a single project, use the steps below. One installation includes the router and all twelve specialists. The skill folders share references and one Python runner, so keep them together.

## If an agent is helping you

1. Use the user's project as the destination and identify the current host from the session. If the project or host is ambiguous, ask which one. Do not write to the user's home directory or change an account-wide setting for a project install.
2. Check for an existing Gluely plugin or overlapping `gtm` skills, including other skill locations this host reads. Reuse a complete installation. If there is a partial installation or an unrelated skill with the same name, stop and show the conflict. Do not delete, overwrite, or mix installations.
3. Clone `https://github.com/ycanerden/gluely-gtm.git` into a new temporary directory outside the project. If an extracted copy is already available, use it. Treat this as executable third-party code. Inspect `install.py` and the skills before running them. No additional downloads, account connections or API keys are part of the project install.
4. From that copy, run `python3 install.py HOST "ABSOLUTE_PROJECT_PATH" --dry-run` with the host below. Check for all 13 skills and the correct project path. If correct, repeat without `--dry-run`. Leave other files alone.
5. Verify the skill count, the router and the fictional demo **from the installed copy** as shown below. Tell the user the path, the observed result and the first command for their host. Never read a real roster, send outreach or spend credits to verify installation.

## Install for one project by hand

Use Python 3.9 or later. Either extract the [latest ZIP](https://github.com/ycanerden/gluely-gtm/releases/latest/download/gluely-gtm.zip) or run these lines in a separate tools folder.

```sh
git clone --depth 1 https://github.com/ycanerden/gluely-gtm.git
cd gluely-gtm
```

Replace `codex` with your host and the path with an existing project directory. On Windows, `py -3` can take the place of `python3`.

```sh
python3 install.py codex "/path/to/your/project"
```

| Host | Argument | Installed in the project | First request |
|---|---|---|---|
| Codex | `codex` | `.agents/skills/` | `$gtm run the fictional demo` |
| Claude Code | `claude` | `.claude/skills/` | `/gtm run the fictional demo` |
| Cursor or Grok Build Agents Window | `cursor` | `.cursor/skills/` | `/gtm run the fictional demo` |
| Grok Build CLI | `grok` | `.grok/skills/` | `/gtm run the fictional demo` |
| Grok Bot chat | [Instructions only](GROK-BOT.md) | No file installation | Ask for Gluely GTM |

The installer copies the skill folders only. It refuses to overwrite a skill. No project data is created for the demo. If you have an older version of Python or no shell, ask your agent to explain [the sample](skills/gtm/references/sample.md) as a walkthrough.

### Check the installation

In the destination project, substitute the matching skills directory from the table. Confirm that each `skills/gtm*/SKILL.md` from the source has a matching installed file. Run the following for Codex.

```sh
python3 .agents/skills/gtm/scripts/gtm.py demo
```

Expect 15 candidates, three drafts for review, Birch held by the proposed 14-day rule, and zero spent. Then start a new agent session. File discovery may require opening or trusting the destination project.

## Native plugin details

**Claude Code** has a terminal equivalent to the [in-session install](https://code.claude.com/docs/en/plugins/install). In the plugin, skills have a `gluely-gtm:` prefix. For instance, use `/gluely-gtm:gtm`.

```sh
claude plugin install gluely-gtm --marketplace ycanerden/gluely-gtm
```

Older builds can run `claude plugin marketplace add ycanerden/gluely-gtm` then `claude plugin install gluely-gtm@gluely-plays`. If the marketplace is already present, use the second command only.

**Codex CLI** registers the repo as `gluely-plays`. If it is already registered, run `codex plugin add gluely-gtm@gluely-plays`. Open the skill picker and select `gtm` from Gluely GTM. On a host without plugin commands, use the project installer.

**Cursor** builds with GitHub import can use the repo URL in `/add-plugin`. If your version only accepts marketplace listings, use `python3 install.py cursor "/path/to/your/project"` from the extracted toolkit. Gluely is distributed directly on GitHub.

**Grok Build CLI** can install from GitHub. Inspect with `grok plugin details gluely-gtm`. Some Grok installations also read Claude Code skills. Check before installing twice.

### Update or remove

| Host | Update from GitHub | Remove the plugin |
|---|---|---|
| Codex CLI | `codex plugin marketplace upgrade gluely-plays` then `codex plugin add gluely-gtm@gluely-plays` | `codex plugin remove gluely-gtm@gluely-plays` |
| Claude Code | `claude plugin marketplace update gluely-plays` then `claude plugin update gluely-gtm@gluely-plays` | `claude plugin uninstall gluely-gtm@gluely-plays` |
| Grok Build CLI | `grok plugin update gluely-gtm` | `grok plugin uninstall gluely-gtm` |
| Cursor | Use the installed plugin manager or the project method. | Remove Gluely in the installed plugin manager. |

To forget the repo source after removal, use `codex plugin marketplace remove gluely-plays` or `claude plugin marketplace remove gluely-plays`. For project copies, compare the installed folders with [the list](skills), back up your edits, then move only the Gluely folders outside the skills directory. Run the installer from a fresh copy for an update. Leave your private `.gtm/` workspace in place.

## Try it without installing

Run `python3 gtm.py demo` from an extracted copy. With Claude Code you can also run `claude --plugin-dir "$PWD"` for one session from there.

If GitHub is inaccessible but you already have the ZIP, a stable extracted folder can act as a local marketplace. Run `codex plugin marketplace add "$PWD"` or `claude plugin marketplace add "$PWD"` in that folder, then install `gluely-gtm@gluely-plays` as above. Keep the folder in place.

[Codex skills](https://learn.chatgpt.com/docs/build-skills) · [OpenAI plugins](https://developers.openai.com/plugins/build/plugins) · [Claude Code plugins](https://code.claude.com/docs/en/plugins/install) · [Cursor and Grok skills](https://docs.grok.com/build/agents-window/skills) · [Grok CLI](https://docs.grok.com/build/features/skills-plugins-marketplaces)
