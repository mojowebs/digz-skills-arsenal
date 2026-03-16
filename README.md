# digz-skills-arsenal

Skill content repository for reusable DIGZ/Codex/Claude workflow skills.

## Repo Role

This repo is a content library of skill directories, each centered around a `SKILL.md` contract and optional templates/assets.

Use this repo for:
- authoring skills
- curating skills
- reviewing skill quality and discoverability
- packaging skill content for external consumption

Do not treat this repo as:
- the main product runtime
- the main frontend
- the wrapper/control-plane repo
- a place for runtime caches or session archives

## Boundary

This repo is currently nested inside [`Digz-Opendigs-co-repo`](/home/jb/Digz-Opendigs-co-repo), but it is a separate git repository with its own branch state.

That means:
- commits here should be intentional and repo-local
- changes in the parent product repo do not automatically belong here
- this nested-repo relationship should eventually be normalized as either:
  - a proper git submodule, or
  - an external sibling repo outside the product tree

## Current Shape

- approximately 400 skill directories
- one primary `SKILL.md` file per skill
- very light root-level metadata today

## Adjacent Repos

- Product repo: [`/home/jb/Digz-Opendigs-co-repo`](/home/jb/Digz-Opendigs-co-repo)
- Planning/orchestration repo: [`/home/jb/DigzAgent-v0.0.2`](/home/jb/DigzAgent-v0.0.2)

## Immediate Cleanup Guidance

1. Add and maintain root-level metadata here.
2. Decide whether this repo stays nested or moves to a cleaner sibling location.
3. Keep runtime/build/state artifacts out of this tree.
