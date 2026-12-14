# Contributing

This repository holds general-purpose skills and principles that any team can use. Keep each contribution general.

Do not put these in a skill, a principle, an example, or a commit message:

- names of clients, partners, or people other than credited authors
- internal URLs, hostnames, local paths, or private repository names
- tools that exist only inside one company
- secrets, credentials, or personal data

Use neutral examples, such as `acme` or `example.com`.

## Add or change a skill

1. Read `skills/writing-brain-skills/SKILL.md`. It is the standard for a skill in this repository.
2. Create `skills/<skill-name>/SKILL.md`. The `name` field must match the folder name.
3. Validate the skill with the reference validator from the Agent Skills project. This is the check that CI runs:

   ```bash
   uvx --from "git+https://github.com/agentskills/agentskills@f130f348f502d9804278a617f86929846896d2e9#subdirectory=skills-ref" skills-ref validate ./skills/<skill-name>
   ```

   `npx --yes skills-ref validate ./skills/<skill-name>` is a faster check, but it is a third-party port and it is less strict. If the two disagree, the reference validator is correct.
4. Add the skill to the list in `README.md`, in the same pull request.

## Add or change a principle

Principles are in `.valet/memory/principles/`. Follow the format in `.valet/README.md`. If you adapt a principle from another project, name the project and its license in the `source` field.

## Write the text

Follow `skills/writing-guidelines/SKILL.md`. Before you open a pull request, lint the prose you changed:

```bash
python3 skills/writing-guidelines/scripts/prose_lint.py <file.md>
```

The linter is a diagnostic. Read each finding and fix the real problems.

## Pull requests

Open one pull request for each change. CI validates every skill on each pull request. Fix any failure before you ask for review.
