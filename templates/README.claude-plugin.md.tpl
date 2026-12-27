# {{GPT_NAME}} – Claude Plugin {{VERSION}}

Use the ZIP from this delivery as a personal custom plugin in Claude's Plugins
interface where supported by your plan and host. No marketplace is required.

For Claude Code, load the ZIP or its extracted plugin directory for a local
session with `claude --plugin-dir <path>`. The directory must contain
`.claude-plugin/plugin.json` and `skills/` at its root.
Use `claude plugin validate <extracted-directory>` to check the manifest.

## Skills

{{SKILLS}}

Script resources require compatible host execution, dependencies and permissions.
Work in a separate writable workspace, not the installed plugin cache.
Archive validation alone does not establish runtime execution or installation.
