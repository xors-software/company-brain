# company-brain

General-purpose agent skills in the [Agent Skills](https://agentskills.io/specification) format, and a set of short principles for agents. Each skill is one folder under `skills/` with a `SKILL.md`, so any agent that loads Agent Skills can use it.

## Skills

- `basic-code-review/`: review a pull request and report only high-confidence issues.
- `adversarial-code-review/`: attack a change and try to prove it wrong, with numbered findings and a merge verdict.
- `ship-loop/`: take an issue and deliver a CI-green pull request without waiting to be nudged.
- `threat-model/`: write a threat model with code evidence and ranked fixes before an application goes to production.
- `refactor-to-target/`: shrink a branch to a net-line target while keeping or improving its behavior.
- `writing-concept-notes/`: compress a raw idea into a one-page concept note before specification.
- `writing-executable-specifications/`: write an implementation-grade specification with test vectors, conformance levels, and named invariants.
- `writing-guidelines/`: write, rewrite, or audit human-facing prose, with a register guide, an AI-pattern catalog, and a linter.
- `writing-brain-skills/`: the standard for writing, editing, and reviewing a skill in this repository.

## Install

### Claude Code, as a plugin

Run these commands in Claude Code:

```
/plugin marketplace add xors-software/company-brain
/plugin install company-brain@company-brain
```

The plugin installs all nine skills.

### Claude Code, as personal skills

Copy the skill folders into `~/.claude/skills/`:

```bash
git clone https://github.com/xors-software/company-brain.git
mkdir -p ~/.claude/skills
cp -R company-brain/skills/* ~/.claude/skills/
```

To use a skill in one project only, copy its folder into that project's `.claude/skills/` folder instead.

### Other agents

Any agent that loads Agent Skills can use these folders. Copy the folders under `skills/` to the folder where your agent reads skills. Your agent's documentation gives that path.

An agent platform that syncs skill sources, such as XORS Brain, can add this repository as a source. It then syncs every `SKILL.md` it finds.

## Principles

`.valet/memory/principles/` holds principles: short rules that guide open-ended work, such as "remove before you build" or "test what users can observe". Each file is plain Markdown with frontmatter, so you can read them directly or give them to an agent. See `.valet/README.md` for the format.

A platform that syncs memories from a source, such as XORS Brain, can list each principle in every assistant's prompt. An agent then reads a principle before it follows it.

Do not rename the `.valet/` folder. A running server reads principles from that path.

Fourteen principles are adapted from [pstack](https://github.com/backnotprop/pstack) (MIT License, Copyright (c) 2026 Lauren Tan). Each adapted file names pstack in its `source` field.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). To report a security problem, follow [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
