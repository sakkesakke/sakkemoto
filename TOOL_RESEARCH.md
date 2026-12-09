# New planning tools — 7 December 2026

The tools extend Sakkemoto’s independent-work and small-project guides. They are free, browser-local, and work for practice, volunteer and learning projects as well as general work planning. They do not create contracts or financial services.

## Questions found online

- “What counts as a revision?” An actual public question in r/graphic_design: https://www.reddit.com/r/graphic_design/comments/hvycu2/freelancers_help_what_counts_as_a_revision/ . Used to identify a reader problem; forum replies are not treated as an authoritative rule.
- How to define project expectations, revision limits and extra work: Freelancers Union’s firsthand practitioner article, https://blog.freelancersunion.org/2015/02/18/how-fight-scope-creep-politely/ . Read before developing the scope builder.
- How estimated work compares with actual time and resource capacity: official Asana resource-planning documentation, https://help.asana.com/s/article/resource-planning?language=en_US . Read before developing the effort estimator and capacity planner.

These are verified problem examples, not search-volume measurements. No ranking, traffic or income gain is claimed. Original Sakkemoto copy and interfaces; no copied templates, invented testimonials or implied endorsement.

## Deliverables

- `/tools/project-brief-builder/`: a six-part discussion note from reader-supplied answers; explicit completion check, excluded work and review limit. Not a contract.
- `/tools/project-time-estimator/`: task effort ranges plus administration, review time and a user-selected contingency allowance; formula and breakdown included.
- `/tools/weekly-capacity-planner/`: hours available less fixed commitments, administration and reserve; tasks allocated in reader-selected order; fit, partial fit and overload states.

Each page has an original title, description, canonical URL, WebApplication data, method, worked example, FAQs, source and guide links. Added to the tools hub and sitemap, with links from six relevant existing articles. Inputs are never placed into URLs or sent by the authored tools. No storage or third-party dependencies. Text exports contain only reader-selected content and a public page attribution.

## Validation

`node scripts/check_planning.mjs`: checks real example results, zero-hour tasks, invalid and missing values, fractional review counts, bounds, reversed estimate ranges, exact/partial/spare/overallocated weekly capacity, and brief validation.

Full production build: 81 HTML pages (80 public plus 404), assets, form labels, metadata, schemas, all local links/fragments, sitemap, indexing and 804 inventoried migration decisions. Existing Worker checks also cover canonical redirects, downloads and HTTP behavior.

Browser QA on local preview: all three fictional examples produce the documented results; estimate reversed-range error appears; weekly over-allocation appears; copy succeeds; text download completes; reset clears result and disables exports. Desktop layout inspected. A separate narrow mobile viewport and print-dialog preview have not been visually verified.
