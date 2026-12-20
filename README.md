# Modern Java

Engineering principles, practical patterns, and Agent Skills for modern Java development.

## Repository architecture

`src/` contains canonical skill sources, including `SKILL.template.md` entrypoints and skill-local resources.

`policies/` contains canonical shared policies.

`skills/` contains generated, committed Agent Skills that consumers can install directly.

Source templates explicitly include applicable shared policies with directives such as `<!-- @include policies/context-loading.md -->`; composition places the policy text into the generated entrypoint.

Generated skills contain their complete instructions and bundled resources and do not require repository policies, a build step, or build dependencies.

## Contributor workflow

Edit skill sources under `src/` and shared policies under `policies/`; never edit generated files under `skills/` by hand.

Regenerate the distribution after source or policy changes:

```bash
python scripts/compose.py
```

Check that the committed distribution exactly matches the sources without changing files:

```bash
python scripts/compose.py --check
```

Run the dependency-free composition and validation tests:

```bash
python -m unittest discover -s tests -v
```

Validate all generated skills with the dependency-free local validator:

```bash
python scripts/validate_skills.py
```

Pass skill directories as arguments to validate individual skills, for example `python scripts/validate_skills.py skills/data-oriented-java`.

Validation checks required fields, supported optional fields, duplicate and unknown fields, name syntax and directory matching, and description and compatibility length limits against the [Agent Skills specification](https://agentskills.io/specification).

The validator deliberately supports a restricted YAML authoring convention: unindented fields, unambiguous single-line strings, single-quoted strings, JSON-compatible double-quoted strings, folded strings introduced by `>` or `>-` with exactly two spaces of indentation, and `metadata` as a mapping of simple keys to single-line strings indented by two spaces. Names use lowercase ASCII letters, digits, and single hyphens between words. Quote values that could be interpreted as numbers, booleans, or null. Comments, aliases, tags, flow collections, other block scalar styles, and deeper mappings are rejected. This is a repository validator, not a general YAML parser or a complete Agent Skills conformance suite; it does not assess instruction quality or resolve Markdown references.

## Consumer installation and updates

Choose a generated skill directory such as `skills/data-oriented-java/` and copy the complete directory, including its `SKILL.md` and bundled resources, into a skills location supported by the target agent.

To update a skill, replace its installed directory with the complete directory from the refreshed `skills/` distribution so removed resources do not remain behind.

The Agent Skills format defines a directory layout but does not define one installation path or command shared by all agents; follow the target agent's documented skills location and discovery behavior.

## Continuous integration

The `Validate generated skills` workflow checks composition consistency, runs the standard-library tests, and validates generated skills with the local validator on pull requests and pushes. Composition, tests, and validation use only the Python standard library; CI does not download a third-party skill validator or install Python packages.

Repository maintainers should configure the workflow's `validate` job as a required status check in the default branch's protection rules.
