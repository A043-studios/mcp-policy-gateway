# Coordinated disclosure

The Stage 1 findings on third-party systems go to their maintainers before this
paper or its branch is made public.

## CaMeL (google-research/camel-prompt-injection, f083b6b)

- C1 (inverted delete check) and C3 (swapped travel fields): already in open PR #5
  (31 Aug 2026), unmerged. Confirmed against current code. No new report needed;
  a comment on PR #5 noting they are still unmerged.
- C2 (add_calendar_event_participants checks the event, not the participants):
  not in PR #5 or any PR found. Report via the repo's private vulnerability
  reporting (enabled). Draft below.

## Progent (sunblaze-ucb/progent, b02783b)

- P1-P3 (coverage and parsing): no private reporting channel on the repo.
  Email the authors (corresponding author on arXiv:2504.11703). Draft below.
- The policy-update finding (issue #3) is a third party's; cite, do not re-report.

## Status

| System | Finding | Channel | Sent | Response | Fix |
|---|---|---|---|---|---|
| CaMeL | C2 | private report | no | - | - |
| CaMeL | C1, C3 | comment on PR #5 | no | - | PR open |
| Progent | P1-P3 | email authors | no | - | - |

Update this table as reports go out and responses arrive, before publishing.
