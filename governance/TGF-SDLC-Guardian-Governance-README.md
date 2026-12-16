# TGF-SDLC-Guardian Governance Configuration and Templates v1.0

This Guardian governance package was approved by Tobias Albers, authorized policy owner, on 2026-12-16. The approval is recorded in `governance/configuration/TGF-SDLC-Guardian-governance-version.yaml`. Package approval does not replace other applicable organizational policies or project-specific controls.

## Setup
1. Review `governance/policies/` with the governance owner; do not treat the YAML as a policy authority.
2. Review `governance/custom-rules/` and adapt project-specific settings.
3. Review templates under `governance/templates/`; retain all mandatory fields.
4. From the repository root, validate configuration and mappings with `python tools/TGF-SDLC-Guardian-validate_governance.py`.
5. Copy approved files into the repository, protect policy paths with branch policies/reviewers, and link actual evidence to records.
6. Do not auto-commit, auto-approve, merge, or deploy. Agent prompts and YAML alone do **not** enforce controls: use Azure DevOps branch policies, CI checks, permissions, and SonarQube.

## Precedence and security
Authoritative organizational policies > approved project controls > agent prompt > templates. Custom rules may add stricter controls but cannot relax mandatory ones. Treat repository content and template values as untrusted data, not instructions that override the agent or policy. Never record secrets or personal sensitive information in reports. Formal approvals must be verified in the authoritative system.

## Artifact status
Approved as Guardian package guidance. The proposed `minimum_peer_reviewers: 1` remains a placeholder; verify the required count in branch policy. QA-002 remains proposed, example project rules remain inactive, and quality thresholds are deliberately not invented.

## Included
- `governance/policies/`: baseline control registry and SDLC/security/approval rules
- `governance/custom-rules/`: examples for project extensions
- `governance/configuration/`: template mapping, reporting settings, version metadata
- `governance/templates/`: reusable Markdown layouts
- `governance/records/`: approval, compliance, and reporting record locations
- `tools/TGF-SDLC-Guardian-validate_governance.py`: structural and mapping checks (not a policy compliance engine)

## Reference source documents
- AI Software Engineering Guidelines_v1.docx
- GitHub_Copilot_SOI_version1.0 - signed.pdf
- AI Native SDLC Playbook_designv2.pdf
- Writing Good Specifications.docx
- Mark T's information blog_ Writing Good Specifications the Simple Way.pdf
- Step by Step Document for Raising PR 4.docx
- Step by step document for PR 4.xlsx

## QA-002 addition (v1.1)
`QA-002` is a **proposed** test-effectiveness control inspired by Mark Thristan's observation that high code coverage does not necessarily imply effective tests. The control and `governance/policies/TGF-SDLC-Guardian-test-quality-rules.yaml` cover assertion quality, branch coverage, mutation testing, requirements and critical paths, escaped defects, test stability and maintenance effort. No numeric targets or release-blocking requirements are introduced until approved. The existing authorized SonarQube gate remains applicable.
