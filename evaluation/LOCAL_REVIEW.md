# Synthetic local-provider evaluation

Upstream: The-PR-Agent/pr-agent v0.51.0, pr_agent/git_providers/local_git_provider.py.

Use a disposable Git repository containing only synthetic fixtures, with a clean committed HEAD and an existing target branch. Run the local provider on a standard public GitHub-hosted runner, not a laptop. No private repository access or credentials. Keep approval disabled. Local output must be enabled to obtain review.md; this differs from the earlier inactive configuration. Verify the CLI syntax, immutable dependency identifiers, Ollama effective context and runtime before execution. Limit the job to 20 minutes. No paid fallback. A missing, malformed or failed review is not a pass. Detect the deliberate unconditional authorization grant; do not execute the fixture. Local review does not qualify GitHub approval or independent reviewer identity.
