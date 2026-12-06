# Design-partner pilot — SciProof Harness (working name)

## Goal

Test whether a local, vendor-neutral evidence checker solves a real integration problem for a team evaluating AI agents that work on scientific or engineering tasks.

## Scope for a first pilot

One partner-owned, non-sensitive or public case; one documented output schema; no more than ten declared checks; one JSON report; a short handover. The pilot does not execute partner code, rerun a solver, certify scientific validity, store customer data in a hosted service, or rank models publicly. The partner approves the reference values, units, thresholds, files, and any public case materials.

## What the partner receives

A runnable local prototype, a case manifest, a report showing PASS/FAIL/INCONCLUSIVE by check, SHA-256 fingerprints of examined files, an integration note, and an explicit list of unverified assumptions and failures.

## What Samba needs from the partner

A technical owner, a permitted example case, an explanation of current evaluation steps, and feedback on installation, usefulness, false positives, inconclusive cases, and whether this belongs in an existing workflow. Do not request secrets, production credentials, patient data, candidate resumes, proprietary model weights, or confidential logs for the first demo.

## Acceptance questions

- Can a team member install and run it locally without Samba's help?
- Can the output be connected to the team's actual agent or CI with a modest adapter?
- Did the checker reveal an error or missing evidence the current flow would miss?
- Is the report useful to a human reviewer who did not create the evaluation?
- Would the partner repeat this on a second case, and what would they need to approve that?

## Stop conditions

Stop the pilot if the case's rights are unclear, if sensitive material is submitted without an agreed security design, if the partner expects scientific certification, or if a required feature means executing untrusted code. Re-scope before continuing.

## Pilot stage

This is a design-partner invitation, not a production service or a priced offer. Commercial terms should be written only after both sides agree on ownership of code, test cases, outputs, data handling, support, and acceptance criteria.
