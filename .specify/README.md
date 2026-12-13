# Spec Kit in the assembly

The assembly owns the constitution, feature selection and shared templates.
OpenSpec changes and Spec Kit records live inside the spec submodule.
Implementation and its tests live in code. Run from a recursive assembly clone.

The portable Spec Kit core comes from [the pinned openChart assembly](https://github.com/opensoft/openChart/tree/25b8bf0bd4185c34fce1134cec398df9fec76ad5/.specify).
The [manifest](integrations/speckit.manifest.json) records the ten original file hashes.
Keep project additions in templates/overrides. There is no automatic branch, commit
or agent hook. The host supplies Spec Kit skills. Run the scripts with the native
Git for Windows Bash executable from PowerShell on Windows.

Always supply a feature directory under spec/specs. No latest-number inference.
A locally generated feature.json is ignored. Use a separate worktree for a
different feature. See [the backfill](../spec/specs/001-exchange-foundation/spec.md)
and [the workflow](../AGENTS.md).

Preserve GitHub Spec Kit's MIT license with the bundled scripts and templates.
