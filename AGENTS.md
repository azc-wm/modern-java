# Modern Java

Modern Java is a collection of engineering principles, practical patterns, and agent skills for modern Java development.

## Repository principles

- Keep skills independent, composable, and portable.
- Separate domain knowledge from repository governance.
- Maintain a single source of truth for shared policies.
- Prefer explicit conventions over implicit dependencies.
- Introduce tooling only when it solves an established problem.

## Documentation conventions

- Write all documentation in English.
- Use one source line per paragraph or list item.
- Do not hard-wrap Markdown prose.
- Preserve conventional formatting in code examples.
- Distinguish principles, guarantees, trade-offs, and recommendations.
- Avoid redundant explanations and unnecessary abstractions.

## Knowledge architecture

- Keep skill entrypoints focused on core principles, decision guidance, and reference routing.
- Organize references around cohesive engineering concerns.
- Avoid duplicating knowledge across skills and references.
- Make references independently understandable within their intended scope.
- Treat `src/` as the canonical source for skills; each source skill uses `SKILL.template.md` and keeps its bundled resources beside it.
- Treat `policies/` as the canonical source for shared repository policies.
- Treat `skills/` as generated, committed distribution artifacts for consumers.
- Never edit generated skills in `skills/` manually; make changes in `src/` or `policies/`, then regenerate and validate the distribution.
- Include shared policies explicitly in every applicable source template with a standalone `<!-- @include policies/<file>.md -->` directive.
- Keep each generated skill independently usable, with no unresolved directives or dependencies on repository-level policies.
- Keep source and distribution resources at matching relative paths so skill-local references remain valid.
- Follow the restricted frontmatter syntax documented in `README.md`; run `python scripts/compose.py --check` and `python scripts/validate_skills.py` after regeneration.

## Decision guidance

Distinguish contract obligations from overridable design preferences and optional techniques. Give an observable verification for consequential guarantees. Use short references for simple decisions. Keep detailed examples when they demonstrate a failure or trade-off that the short guidance cannot explain. Source folder names must match the published skill name.

## Knowledge density

- Optimize references for agent reasoning rather than human-oriented exposition.
- Explain each principle, guarantee, and limitation once.
- Keep Essentials self-contained and operational.
- Use Detailed guidance to extend Essentials, not restate it.
- Include examples only when they demonstrate a distinct guarantee, trade-off, or failure mode.
- Avoid duplicating knowledge across references. Assign each concern a canonical location.
- Prefer concise explanations over rigid documentation templates.
- Omit content that does not materially improve reasoning or decision-making.
- Keep context consumption proportional to the complexity of the concern.

## Progressive disclosure

Follow the shared [context-loading policy](policies/context-loading.md).

The progressive disclosure and documentation conventions in this file apply to both source references and generated skill resources.

Structure substantial references into two levels:

- `Essentials`: self-contained operational knowledge sufficient for ordinary decisions.
- `Detailed guidance`: examples, deeper reasoning, trade-off analysis, and exceptional cases.

Ensure that:

- Essentials precedes Detailed guidance.
- Essentials does not depend on Detailed guidance for correct interpretation.
- Detailed guidance expands upon Essentials rather than repeating it.
- Section headings provide meaningful navigation.
- References longer than 100 lines include a table of contents.

Do not introduce additional disclosure levels without a demonstrated need.
