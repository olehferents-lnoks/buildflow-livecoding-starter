# BF-204 — Surface Overdue Tasks

This is the task you'll work on during the session. Build it end to end in the
starter repo. Read `CANDIDATE_BRIEF.md` first for how the session works.

## The ticket (as written by the PM)

> **Surface overdue tasks**
> Site managers have told us they lose track of work that has slipped. On a busy
> project the task list gets long and it's hard to see what has fallen behind.
> We want them to be able to see overdue tasks easily.
>
> *Acceptance criteria (rough — written quickly by the PM):*
> - A user can see which tasks are overdue.
> - A user can filter the list down to just the overdue ones.

This is intentionally close to what a real ticket from our PM looks like —
including how rough it is. Part of the exercise is sharpening it with us before
and while you build.

## What this means in practice

It's a thin **full-stack** slice — a change on both ends:

- **Backend (Django + DRF):** extend the tasks API so overdue tasks can be
  retrieved.
- **Frontend (React + TS + Ant Design):** let a user filter the list down to
  overdue tasks, and see at a glance which tasks are overdue.

How exactly you model and expose that is your call — talk it through with us.

## If there's time — likely follow-ups

A real ticket rarely ends where it started. Depending on pace, we may explore one
or two follow-ups together during the session — for example:

- A **"due soon" heads-up**, so managers can act *before* a task slips, not only
  after it already has.
- **Overdue counts per project** on the projects overview, so managers can see at
  a glance which sites need attention.

You don't need to build these up front. But it's worth keeping them in mind so
your first slice doesn't paint you into a corner.

## Scope & time

You have ~45 minutes. A small, correct, well-reasoned slice beats a large,
hand-wavy one. Don't gold-plate: if you spot extra work worth doing, say so and
we'll decide together what's in scope for today.

## Where you'll work

Everything lives in `starter-repo/` (Django API + React/TS UI). Setup and an API
reference are in `starter-repo/README.md`. Use whatever AI coding tools you
normally work with.
