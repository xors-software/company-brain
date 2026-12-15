# .valet

Content that an agent platform syncs from this repository into agent memory. A platform such as XORS Brain reads this folder when this repository is a content source with the memories kind turned on.

Do not rename this folder. A running server reads this path.

## What lives here

- `memory/principles/`: principles. A principle is a rule that guides open-ended work. The platform lists each one in every assistant's prompt, and an agent reads the body before it follows the rule.

The platform mounts `memory/<path>` at `lib/<path>` in the memory of the source's owner, so these files are read-only there. To change a principle, open a pull request here.

## Principle format

Each file is Markdown with frontmatter:

- `type: principle`
- `title`: the rule in a few words. The index shows it.
- `description`: when the rule applies, in one line. The index shows it.
- `source`, `owner`, `last-verified`: provenance. For a principle adapted from another project, `source` names the project and its license.

The body gives the rule, the reason, and one example. Keep each principle short. If your platform has a validate command, run it before you merge.

## Owner and canonical source

Canonical source: this folder.
