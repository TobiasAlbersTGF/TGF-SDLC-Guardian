# TGF-SDLC-Guardian

## GitHub Copilot agent

The project-agnostic **TGF SDLC Guardian** custom agent is available at [`.github/agents/TGF SDLC Guardian.agent.md`](.github/agents/TGF%20SDLC%20Guardian.agent.md). Open this repository (not just a different project folder) in VS Code, select **TGF SDLC Guardian** in Copilot Chat, and describe the project or SDLC task. The agent needs this repository in the active workspace to read the bundled governance files; when working in another repository, add this repository to the VS Code multi-root workspace or provide the approved governance files.

The agent embeds the governance control profile, stage gates, template mappings, and artifact requirements from the [Integrated Master Prompt v3 (Draft)](TGF_SDLC_Guardian_Master_Prompt_v3_DRAFT.md) and [`TGF_SDLC_Guardian_Integrated_v3_DRAFT/`](TGF_SDLC_Guardian_Integrated_v3_DRAFT/), so it can apply that snapshot even when the bundle is not mounted. The repository files remain the source of truth: update the embedded profile when they change and verify current approval status before controlled work. These materials are drafts; they are not proof of approved organizational policy.
