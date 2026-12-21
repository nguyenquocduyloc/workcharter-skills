# Domain checklist: design and UX

Load when the objective is how something looks, reads or is used: interfaces, flows, documents, visual identity. It feeds your research and your questions; it never replaces them. Follow the selected intensity's question rules.

## Key questions to settle

- Who uses it, in what situation, on what device or medium, and with what ability or constraint?
- Which details must be legible at each viewing distance and in grayscale or photocopies? What weather or wear must it withstand outdoors?
- Which production defects should the maker check for, such as generated-image artifacts or text clipped during export?
- What is the one task it must make easy, and what does failure look like for the end user?
- Is there an existing design system, brand guide or convention to follow, or is this a first decision?
- What must be accessible, and to which level of standard?
- How will you test it with real end users, and what would make you change it?
- What states exist beyond the happy path: empty, loading, error, long text, no network?

## Frameworks to draw on

- Usability heuristics: a short list of general rules (visibility of status, error prevention, consistency) for reviewing a flow.
- WCAG accessibility: the testable criteria for perceivable, operable, understandable and robust content; state the target level.
- Information architecture and card sorting: group and name content the way end users expect to find it.
- End-user journey and task flow: map steps and decisions end to end before drawing screens.
- Design tokens and a component system: keep colour, type and spacing as shared named values.
- Usability testing with a small group: small rounds of testing find many major problems early.

## Red lines

- Never rely on colour alone, or on hover alone, to carry meaning.
- Never ship text below a readable contrast ratio or an interactive target too small to hit.
- Never skip keyboard use and a screen-reader check on an interface.
- Never present a preference as a usability finding: say what was observed.
- Never copy visuals, wording, fonts or images without permission; check the license and attribution.
- Never hide a charge, preselect consent, or obstruct refusal, withdrawal or cancellation.

## Builder skill to look for

A skill of the kind that helps a builder produce interface code, layouts or documents to a stated design system, or audit an existing one for accessibility. Third-party design skills vary widely, so vet each one before you recommend it, and record the source, revision, author and license you checked. Installing a third-party skill runs someone else's code (and possibly hooks) in the user's environment, so it is a costly-to-reverse choice. The user decides after vetting. Check:

- **Size**: how much text it loads on every use; a large body costs every session that loads it.
- **Hooks**: whether it installs hooks that run at install time or when a session stops; do not recommend one that runs commands the user did not ask for.
- **Audit flags**: whether an independent scan or registry flags it; read the flags and do not wave them away.
- **License**: whether the license permits your use and redistribution, and the source is stated.
- **Scope**: whether it does one clear job, and asks for only the files and permissions that job needs.
