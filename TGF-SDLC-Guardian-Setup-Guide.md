# TGF-SDLC-Guardian: colleague setup guide

This guide describes the local setup observed on Tobias Albers' Windows machine and the minimum requirements for a colleague to use the personal **TGF SDLC Guardian** agent in VS Code.

## Required

- **Windows 10 or 11** for the same paths and commands shown here. Other operating systems can use the agent with their equivalent user-profile paths.
- **Visual Studio Code**, with Copilot Chat/agent mode available. Observed version: `1.139.1`. Colleagues can use a current supported VS Code version; matching this exact version is not required.
- **GitHub account and repository access** to [TGF-SDLC-Guardian](https://github.com/TobiasAlbersTGF/TGF-SDLC-Guardian).
- **GitHub Copilot access** enabled for the user's account or organization. Sign in to GitHub in VS Code and select the Copilot harness in Chat. A license or organization seat may be required.
- **The personal agent definition and its support bundle**, installed together:

  ```text
  %USERPROFILE%\.copilot\agents\TGF-SDLC-Guardian-Agent.agent.md
  %USERPROFILE%\.copilot\TGF-SDLC-Guardian\
  ```

  The bundle contains the master prompt, governance YAML, templates, and validator. Preserve the directory structure. Do not select the support folder as the agent; select **TGF SDLC Guardian** from the agent picker.

## Optional, depending on the work

- **Python** to run `tools/TGF-SDLC-Guardian-validate_governance.py`. PyYAML enables the validator's YAML mapping checks; without PyYAML, it reports that only its basic required-file check is available. The Python interpreter version on the reference machine was not verified.
- **Python, Pylance, Python Environments, and Python Debugger extensions** for Python development. Installed on the reference machine:
  - `ms-python.python` `2026.14.0`
  - `ms-python.vscode-pylance` `2026.4.1`
  - `ms-python.vscode-python-envs` `1.46.0`
  - `ms-python.debugpy` `2026.6.0`
- **Markdownlint** for Markdown linting. Installed on the reference machine: `davidanson.vscode-markdownlint` `0.63.1`.
- **Databricks-specific tooling** only when the project requires it. This setup inspection did not find a Databricks VS Code extension or Databricks CLI, so neither is part of the confirmed Guardian installation.

## Reference machine inventory

Observed applications and tools:

| Component | Observed version/status | Required for Guardian? |
|---|---|---|
| Windows | Windows machine; exact edition/build not inspected | Only for these exact Windows paths |
| Visual Studio Code | `1.139.1` | Yes |
| Git for Windows | Installed | Recommended for cloning/updating the source repository |
| GitHub Copilot Chat / agent picker | Available and working | Yes; requires Copilot access |
| Python | A `python.exe` command shim exists; runtime version not verified | Only to run the validator |

Other VS Code extensions observed but not required for the Guardian:

- `github.codespaces` `1.18.17`
- `ms-azuretools.vscode-azure-github-copilot` `1.0.256`
- `ms-azuretools.vscode-azure-mcp-server` `3.0.53`
- `ms-azuretools.vscode-azureresourcegroups` `0.13.3`
- `ms-azuretools.vscode-containers` `2.5.3`
- `ms-vscode.vscode-chat-customizations-evaluations` `1.0.9`
- `ninoseki.vscode-mogami` `0.6.2`

The VS Code extension inventory did not report a separate GitHub Copilot extension package; Copilot agent functionality was nevertheless available in the observed VS Code session. Do not assume that every organization or VS Code installation exposes Copilot without the required account entitlement and enabled Chat experience.

## Install and verify

1. Install/update VS Code and GitHub Copilot access; sign in to GitHub in VS Code.
2. Clone or open the Guardian repository and copy its current personal agent file and support bundle to the paths above. Check each destination first; never overwrite local changes without consent.
3. Run **Developer: Reload Window** in VS Code.
4. Open Copilot Chat, select the **Copilot** harness, and choose **TGF SDLC Guardian** in the agent picker.
5. To verify the governance package, run this from its root:

   ```text
   python tools/TGF-SDLC-Guardian-validate_governance.py
   ```

   A successful structural check does not itself prove policy approval or technical enforcement.

## Install using GitHub Copilot

Open VS Code with the **Copilot** harness selected and ask Copilot to install or verify the personal agent by pasting this prompt:

```text
Please install or verify the TGF SDLC Guardian as a personal VS Code Copilot agent for this user.

Use this official repository as the source:
https://github.com/TobiasAlbersTGF/TGF-SDLC-Guardian

Use the latest content from the main branch. Install:
- The agent definition at %USERPROFILE%\.copilot\agents\TGF-SDLC-Guardian-Agent.agent.md
- The supporting files under %USERPROFILE%\.copilot\TGF-SDLC-Guardian\

Before changing anything:
1. Check whether these locations already contain files.
2. Preserve existing local changes. Do not overwrite or delete anything without asking me first.
3. Keep the repository's directory structure for the master prompt, governance YAML files, templates, and validator.
4. Do not commit, push, or change any GitHub repository content.

Verify that:
- The agent definition is valid for the Copilot harness and marked user-invocable.
- Its references to the support bundle resolve from the personal agent location.
- All template paths in the governance mapping exist.

Report the files installed or already present, any conflicts or verification failures, and how to reload VS Code and select "TGF SDLC Guardian" from the agent picker. Do not claim installation succeeded unless you checked the resulting files.
```

Copilot may not have permission to access another machine's user profile or execute file operations. In that case, use this prompt as a checklist and install the files yourself; never approve overwriting local changes without reviewing them.

## Governance and permissions

The package records Guardian policy-owner approval, but does not grant access to organizational policies, GitHub repositories, Azure DevOps, Databricks workspaces, or Copilot licenses. Colleagues must have their own authorized access. QA-002 remains proposed, and example project controls remain inactive unless separately approved.

## Sources

- [Guardian repository](https://github.com/TobiasAlbersTGF/TGF-SDLC-Guardian)
- [VS Code custom agents](https://code.visualstudio.com/docs/agent-customization/custom-agents)
- [VS Code custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)
