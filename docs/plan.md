# Repository plan

This file is the canonical repository plan on stable `main` and contains
unfinished work only. Agents working on any lane must read this `main` copy;
branch-local copies are not independent plans.

Governance-only changes to `AGENTS.md`, `docs/plan.md` and
`docs/handoff.md` use a short-lived `docs/*` branch created from `main`
and return directly to `main` through repository-local `/merge`. Do not
create a `main -> dev` sync merely to copy plan/handoff metadata.

## Status — maintenance only

Owner decision, 2026-12-12: active SCPF catalog development is paused.
The repository remains available as a maintained SCPF reference catalog.
Do not start new models, feature changes, dependency upgrades or migration
work without explicit owner direction.

## Current maintenance

The catalog stabilization (#504) is complete. MAIN contains the accepted
43 model variants and its full build and Pages publication passed.

- #508: update the SCPF dependency repository name to
  `brainboxemb/lib.py.cad.scpf`, retaining v0.27.0, and qualify and publish
  the unchanged catalog through the normal integration policy.
- #509: reconcile this maintenance guidance and external ownership.

## Deferred work

Existing open issues and PRs remain evidence or backlog, not active work.
The EXP branch is a historical CBPF migration/qualification lane; preserve it
and its generated evidence without integrating it into this SCPF baseline.
The rolling TEST scope is historical review output, not stable evidence.

The completed #310 experiment is no longer an active task. Its accepted
outcome and the subsequent coupler changes remain in the issue/PR history.

## Mandatory integration rule

Every source-branch integration uses a PR conversation comment:

```text
/merge
```

Direct merge API calls, auto-merge and UI/manual merge fallback are forbidden.

## Accepted architecture

- stable `main` owns the canonical repository plan and handoff state;
- permanent source lanes are `main`, `dev` and `exp`; `test` is output
  only and never a source branch;
- normal short-lived product/model/module work may target `dev` or `exp`;
- temporary -> `dev`/`exp` uses squash; `dev <-> exp` uses explicit merge
  commits; `exp -> main` is forbidden; stable promotion is `dev -> main`;
- work branch selection comes from matching `build.yml`;
- incremental `dev` and `exp` CI use each lane's last successful
  push/workflow_dispatch baseline; `main` CI is full;
- `process: false` keeps a model owner discoverable and explicitly selectable
  on a matching work branch while excluding it from automatic/full permanent-lane
  model selection and automatic dependent expansion;
- Forge v0.27.0 / SolidCraft 0.50.0 / runtime v0.3.8 is the released baseline;
- generated `build` branch contains `main/`, `dev/`, `exp/` and one
  rolling `test/` scope;
- matching temporary `build.yml` opts into review publication with
  `output.scope: test`; PR execution remains bounded while publication
  materializes a complete rolling review catalog from durable `build/dev`
  plus selected candidate model replacements;
- rolling test evidence retains exact source branch/SHA plus optional exact
  Forge qualification SHA; no per-PR output directories or cleanup lifecycle;
- Pages publishes stable `/`, development `/dev/`, experimental `/exp/`
  and current rolling review `/test/` in one generated `gh-pages` tree;
- Basic / Components / Sub Assemblies / Assemblies taxonomy;
- metadata-driven Display / MFT grouping;
- generic CAD CI/build/Pages behavior is inherited from
  `brainboxemb/template.cad.model-project` rather than reimplemented locally.
