# TGF-SDLC-Guardian

Project-agnostic, human-governed SDLC guidance, governance configuration, and documentation templates for the TGF-SDLC-Guardian.

## GitHub Copilot agent

The custom agent is [`TGF-SDLC-Guardian-Agent.agent.md`](.github/agents/TGF-SDLC-Guardian-Agent.agent.md). Open this repository in VS Code and select **TGF SDLC Guardian** in Copilot Chat. When using it from another project, add this repository to the active VS Code multi-root workspace so the agent can read the master prompt and governance files.

The agent references the source files in this repository; it does not embed a copied snapshot. Keep the master prompt, YAML configuration, and templates as the single source of truth.

## Repository layout

- `TGF-SDLC-Guardian-Master-Prompt-v3-DRAFT.md` — detailed lifecycle workflow and controls.
- `governance/policies/` — draft control registry, lifecycle, security, approval, and test-quality rules.
- `governance/custom-rules/` — inactive examples for project-specific extensions.
- `governance/configuration/` — version, reporting, and template-mapping settings.
- `governance/templates/` — named templates for SDLC artifacts and reports.
- `tools/` — structural validation tooling.

YAML statuses and approval fields are authoritative for the draft package's current state. The materials are not approved organizational policy and do not enforce branch, CI, security, or release controls by themselves.

## Validation

From the repository root, run:

```text
python tools/TGF-SDLC-Guardian-validate_governance.py
```

The validator checks required files, template mappings, and basic structure. A passing result is not policy approval or proof of technical enforcement.

## Testing guidance

For code changes made in a project using this Guardian, add or update focused unit tests for changed behavior using that project's conventions, then run the narrowest relevant tests. Follow applicable approved test-first requirements. QA-002 test-effectiveness checks in this repository remain proposed unless formally approved.
