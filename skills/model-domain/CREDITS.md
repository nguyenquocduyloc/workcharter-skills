# Credits: model-domain

`model-domain` adapts Matt Pocock's `domain-modeling` skill for workcharter. This record keeps the
source, revision, author, license, local changes and import date required of a third-party import.

| Field | Value |
|---|---|
| Source | https://github.com/mattpocock/skills |
| Source path | `skills/engineering/domain-modeling/` |
| Source commit | `b2fb44151ea2afdfc7a15b5928eff495285e2dc4` |
| Author | Matt Pocock |
| License | MIT |
| Import date | 2026-12-07 |

## Local changes

The adaptation keeps the active discipline: challenge terms, sharpen fuzzy language, test
edge-case scenarios, cross-check the code, record terms as they settle, and offer a decision record
only when it passes three tests. The rest changed for workcharter:

- Glossary location: the existing project glossary, with a lazily created root **GLOSSARY.md**
  fallback. The upstream single- and multi-context layouts and
  `GLOSSARY-MAP.md` are dropped.
- Role routing: the skill puts settled terms into its report when another agent started it or somebody
  else is editing the glossary. In a project with roles, the advisor records settled terms in the `## Terms` section
  of its advisor plan, the brief carries them, and the orchestrator updates the glossary. A research
  agent using `research-question` proposes outside-to-project term mappings in its research output.
  Otherwise the skill edits the glossary directly.
- Decision records: the upstream ADR folder is replaced by the optional `record-decision` skill
  or a decision summary in the handoff. Both require a decision that is hard to reverse, surprising
  without context and the result of a real trade-off.
- The body is rewritten within the 40-line skill limit, in tool-neutral words, and adds the
  untrusted-data boundary and the secret and private-data guardrail.

## Upstream license

MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
