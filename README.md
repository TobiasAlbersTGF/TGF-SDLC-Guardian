# TGF-SDLC-Guardian

## GitHub Copilot agent

The project-agnostic **TGF SDLC Guardian** custom agent is available at [`.github/agents/TGF SDLC Guardian.agent.md`](.github/agents/TGF%20SDLC%20Guardian.agent.md). Open this repository (not just a different project folder) in VS Code, select **TGF SDLC Guardian** in Copilot Chat, and describe the project or SDLC task. The agent needs this repository in the active workspace to read the bundled governance files; when working in another repository, add this repository to the VS Code multi-root workspace or provide the approved governance files.

The agent embeds a snapshot of every other tracked text file in this repository, including the [Integrated Master Prompt v3 (Draft)](TGF_SDLC_Guardian_Master_Prompt_v3_DRAFT.md) and [`TGF_SDLC_Guardian_Integrated_v3_DRAFT/`](TGF_SDLC_Guardian_Integrated_v3_DRAFT/), so their contents are available in the agent instructions even when separate files are not mounted. The snapshot is tied to a source commit; it is not automatically synchronized. When repository content changes, refresh the snapshot and verify its hashes before claiming it is current. The repository files remain the source of truth, and these materials are drafts—not proof of approved organizational policy.
