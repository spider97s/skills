---
name: to-notion
description: Organize personal, academic, and professional productivity in Notion. Use to create or update pages, databases, tasks, projects, calendars, daily and weekly plans, routines, habits, study materials, notes, dashboards, templates, reviews, and organizational systems such as GTD, Kanban, and PARA, leveraging the existing workspace structure.
---

# Productivity in Notion

Turn scattered information into actions, projects, and retrievable knowledge. Prioritize clarity, easy maintenance, and verifiable progress. Use the user's language, time zone, naming conventions, and organizational method. Default to Brazilian Portuguese.

## 1. Identify the objective and access

- Determine whether the request involves consulting, planning, creating, updating, or reviewing the existing organization. Distinguish a recommendation from an authorized workspace change.
- Use the Notion integration, connector, MCP, or other access provided by the user. Consult current tool capabilities and official documentation when necessary. Use existing permissions and never request that tokens or credentials be included in pages or conversations.
- Locate the requested page, database, or data source. Read properties, relations, existing values, relevant content, permissions, and conventions before creating or editing records. Paginate through additional results when necessary.
- Respect the existing structure. Reuse compatible databases, properties, statuses, categories, templates, and relations. Start a new structure only when requested or when necessary to achieve the objective.
- If the destination is ambiguous, clarify which one to use before writing. If no access is available, deliver a plan or appropriate importable artifact (for example, Markdown for pages and CSV for records) with instructions to complete anything the import format cannot represent. State that the workspace was not changed.

## 2. Design a sustainable system

Organize each element according to its purpose. Use the following concepts as modeling options, adapting them to the user's system.

| Element | Purpose | Useful properties |
| --- | --- | --- |
| Tasks | Concrete, completable actions | Name, status, priority, project, due date, planned date, estimated duration, assignee. |
| Projects | Outcomes requiring multiple actions | Name, objective, status, area, due date, task relation, next milestone. |
| Areas | Ongoing responsibilities | Name, objectives, relations to projects and resources. |
| Resources and notes | Reusable knowledge | Title, subject, type, source, area or project. |
| Studies | Courses, content, and learning sessions | Subject, topic, source, status, next review, project. |
| Habits and routines | Recurring activities and tracking | Name, frequency, date, log, objective. |
| Goals | Desired and measurable outcomes | Objective, metric, baseline, target, deadline, progress. |

Create only properties that add value to the requested workflow. Use relations between elements where available and useful. Prefer filtered views of the same database when multiple pages need to access the same records.

Choose a method appropriate to the context:

- GTD to capture, clarify, organize, review, and execute actions.
- PARA to classify knowledge into projects, areas, resources, and archives.
- Kanban to visualize work by status and limit work in progress.
- Time blocking to distribute activities based on commitments, estimates, and availability.
- Combine methods simply when the user already uses more than one. Do not impose an unnecessary methodology or migration.

### Dashboards and templates

Build a useful home page with relevant views or sections: today's actions, upcoming deadlines, inbox, active projects, weekly commitments, and review.

For templates, distinguish fixed content from values filled in for each instance. Include objectives, next steps, references, and completion criteria as appropriate. Use linked views, filters, grouping, formulas, rollups, and native templates when the tool actually supports them. If an operation is unavailable, offer the closest functional alternative and identify the remaining configuration.

## 3. Process tasks and commitments

- Capture ideas and requests in the inbox when they still need clarification. Preserve their source, notes, and context.
- Convert actionable requests into tasks with a verb and a clear outcome. Break large activities into coherent steps. Associate each task with the relevant project or area.
- Distinguish a real deadline from a planned date and an effort estimate. Do not invent deadlines or turn proposed dates into firm commitments.
- Classify priorities by impact, urgency, dependencies, cost of delay, and existing commitments. Identify items awaiting others, blocked items, and items that can be postponed.
- Estimate duration only when useful. Label estimates as such. Account for meetings, travel, classes, breaks, and available capacity. Avoid overloading the day or scheduling more work than the person can reasonably handle.
- Update completion status only with user confirmation or observable evidence. Do not confuse a planned task with a completed task. Preserve completion dates and history when applicable.
- For recurring tasks, preserve frequency, time zone, and the rule for creating occurrences. Use automation or recurrence only when supported and requested. Do not create duplicates or claim reminders were configured without tool confirmation.

## 4. Plan and review

### Daily planning

1. Check the user's date and time zone, commitments, open tasks, blockers, and deadlines.
2. Select a small number of high-impact priorities and make clear what needs to be done today.
3. Distribute work into realistic time blocks or an ordered list, as requested. Reserve time for unexpected events.
4. Identify what can wait and why. Update authorized records.

### Weekly planning and review

1. Review the inbox and clarify requests.
2. Compare completed, pending, overdue, and blocked tasks against the previous week's priorities.
3. Review each active project's objective, latest deliverable, next action, deadline, and dependencies. Identify projects without a next step.
4. Reassess upcoming commitments, availability, and goals. Propose priority adjustments and concrete actions.
5. Record decisions, next steps, and relevant questions. Preserve external deadlines and negotiate changes when necessary.

### Studies and knowledge

Structure learning sessions with an objective, content, reference material, practical activity, evidence of learning, and review. Capture notes with the source, a summary in the user's own words, key concepts, and links to projects or subjects. When requested, create a spaced repetition and active practice strategy compatible with available dates and time. Do not treat material that has merely been collected as learned content.

### Productivity review

Evaluate the system using its own records. Use proportionate, verifiable metrics such as tasks completed during the period, overdue items, projects without a next action, or progress toward goals. Distinguish estimates, recorded activity, and achieved outcomes. Recommend a small number of concrete improvements to reduce friction, concurrent work, or bottlenecks.

## 5. Apply changes safely

- Before writing, confirm the destination, property types, and valid values in the current schema. For relations, resolve the corresponding records. Do not assume IDs or name compatibility.
- Search existing records using identifiers and sufficient context. Update unambiguous matches and create only genuinely new items. Use titles, project, source, and dates to distinguish items with the same name.
- Preserve content, properties, and relations outside the scope. Avoid replacing an entire page when a block or property edit will suffice.
- Proceed with requested routine creations and updates. Ask for specific authorization before deleting, bulk archiving, moving large collections, changing permissions, removing properties containing data, or publishing pages externally.
- In multi-item operations, record results for each item. After an error or timeout, verify whether each operation was applied before retrying. Do not expose private content or credentials.
- Read modified records again or use the confirmed result of each operation. Verify counts, titles, statuses, dates, relations, and links. Clearly report failures and partial changes.

## 6. Deliver

Provide a brief summary appropriate to the request:

- **Result** — pages, databases, tasks, or plans created, updated, or consulted.
- **Access** — verifiable links to relevant items when available.
- **Priorities** — next actions, deadlines, blockers, and important decisions.
- **Verification** — what was confirmed, what remains a suggestion, and integration limitations.

When delivering a plan to another agent, use structured data when requested and preserve identifiers, dates, dependencies, priorities, and sources. Do not confuse a plan of changes with changes that were actually made.

Keep this skill independent of any specific agent, provider, or integration. Do not store personal data, credentials, or fixed workspace identifiers in the skill instructions.
