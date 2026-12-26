---
name: write-doc
description: Creates or updates a documentation page using the right Diataxis type and a one-sentence summary. Use whenever adding, changing, moving or deleting a doc.
---
# Write a doc

Use this when a change makes documentation wrong or incomplete, or when a reader needs a page that does not exist. Verify claims against the material or process being documented and resolve disagreements before writing.

1. Pick exactly one type by the reader's need:
   - **tutorial:** a beginner learns by doing; the steps must work every time.
   - **how-to:** someone who knows the basics solves one task; a recipe.
   - **reference:** someone looks up a fact; accurate, complete, no opinions or instructions.
   - **explanation:** someone wants to understand why; context, trade-offs, history.

   If the page needs two types, write two pages and link them.
2. Check the docs index if present. Otherwise search the existing material for the same reader need. Update an existing page rather than adding a near-duplicate.
3. Use the project's page creator if available (optional integration: docs-tooling). Otherwise create a plain Markdown page in the project's docs location or the working directory. Give it a title and a one-sentence summary a stranger can judge it by.
4. Write it from the reader's problem to the outcome: one job per page, split when it passes about 4,000 words. Link related material and sources. Is it for people outside the project, such as a README? A suggestion: let a fresh small model that knows nothing else read it and say what it does not understand.
5. Follow the project's source and verification-date conventions. If none exist, list the sources and date checked on the page when they help the reader verify it.
6. Delete or mark deprecated anything the change makes wrong. A stale page is worse than none. Is there no Git that holds the old page? Then mark it, and ask before you delete.
7. If docs tooling is available, regenerate any generated index and run the project check. Otherwise update a hand-maintained index if present and check the page by reading it and following its links. Name unavailable docs tooling when reporting which checks you ran.

## Verify

- The page has one type and one job, and any index lists it with its summary.
- Every step works and every path and link resolves.
- No page the change made wrong is still active.
- The project check or manual review passes.

## Stop and ask

- The page would need two types: split it instead of guessing.
- The fact is unverified, or the sources disagree and you cannot tell which is right.
- You would delete something that is not yours to delete, or the page would contain a secret or a personal path.
