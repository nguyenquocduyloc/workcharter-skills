# Reviewer strength

Whoever chooses a reviewer reads this, in every place, and the reviewer when [Finish a review](finish-review.md) sends it here.

Tier 1 defaults to a reviewer model at least as strong as the builder's and at least at the `medium` floor.

The owner declares the strict-reviewer class in the committed project mapping, `agents/models.md` (optional integration: model-mapping). The personal mapping can supply model assignments but cannot declare or override that class.

With a declared class, use a model the review tool can start from that class. Prefer a different model at least as strong as the builder's. Otherwise use the builder's model if it is in the class and can be started. If neither is possible, stop and ask unless the user-choice rule supplies a reviewer.

With no declared class, use the strongest model the review tool can start. Prefer a different model if tied with the builder's. If the only startable model is weaker than the builder's, use it under this fallback and record reduced assurance. If no model can be started, stop and ask.

At Tier 2 only, using the builder's model requires its highest available effort plus the cold reader. Apply the ordinary cold-reader triggers at other tiers. For a same-model Tier 2 review, follow `case-breakdown/references/method-cold-reader.md` before the first review, even for code-only changes. Read it from the trusted default branch or the `case-breakdown` sibling skill in a trusted installation. If neither source is available, use the definition of a cold reader in [Request a review](request-review.md#the-evidence-before-the-review).

If the user chooses a reviewer who would not meet the tier's default model requirements, use that choice only with recorded acceptance. The review record and pull request text both name the model as the user's choice and carry the acceptance as [The person's word](persons-word.md) says. Without recorded acceptance, apply the default model requirements. A Tier 1 choice is documented under the user's reviewer choice.

Reduced assurance labels a Tier 2 review in exactly three cases: the project has no declared strict-reviewer class, the reviewer uses the builder's model, or the user chooses a reviewer below the default Tier 2 model requirement with recorded acceptance. Record the label and every applicable reason in the review record and pull request text. The Tier 2 review still requires a fresh reviewer-role session, security lens and mechanical evidence. Use `review.md`, a light item's `## Review`, or the record that the place file names when the project has no tracker. Hand the wording to the orchestrator, who puts it in the PR text.

The owner's confirmation before a merge is in [Merge](merge.md#owner-confirmation).
