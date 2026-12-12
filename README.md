# 2026-011-02.cad.scpf.catalog

**Status: maintenance only.**

This repository is the maintained SCPF reference catalog for SolidCraft CAD
models. It preserves the accepted model sources, generated CAD files and
verification evidence. Active model development takes place in the
[CBPF catalog](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog).
New SCPF models, feature changes and dependency upgrades require explicit
owner direction.

- [Stable catalog](https://brainboxemb.github.io/2026-011-02.cad.scpf.catalog/)
- [SCPF library](https://github.com/brainboxemb/lib.py.cad.scpf)

## Repository architecture

- `main` is the stable SCPF reference catalog.
- `dev` is available for explicitly selected maintenance.
- `exp` preserves historical CBPF migration and qualification work; it is not
  an active SCPF development lane.
- `build` contains generated CAD evidence for the permanent source scopes
  and one rolling historical review scope, `test`.
- `gh-pages` contains the published website, rebuilt separately after
  successful permanent build publication.
- Root `ci.yml` owns the SCPF and SolidCraft dependency pins; each model
  owns its own `ci.yml`, `model.yml` and source.

## Historical source

The original CAD repository
`brainboxemb/2026-011-02.cad.solidcraft.OLD` remains a read-only geometry
and provenance reference. The staged migration and its acceptance evidence
remain available in issue #1 and the repository history. They are not an
active development plan.

See [the canonical maintenance plan](docs/plan.md) for current work and
[agent guidance](AGENTS.md) for integration rules.
