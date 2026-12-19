# AMS Advanced Content Experience

**Status:** Implemented in the MVP frontend  
**Engine:** \x60AMSContent\x60 2.0.0  
**Templates:** \x60AMSTemplates\x60 1.0.0  
**Scope:** Browser-side presentation; no database migration.

## Included capabilities

- One shared Markdown renderer for Academy lessons and Prompt Lab content.
- Editorial callouts: NOTE, TIP, IMPORTANT, WARNING, CAUTION, DEFINITION, EXAMPLE, ERROR, TASK and ACCEPTANCE.
- Interactive, keyboard-accessible flow diagrams rendered as local SVG; no external diagram service or CDN.
- Heading anchors, generated table of contents, active-section indication and reading progress.
- Reading position stored locally by language and lesson ID in the unified curriculum.
- Seven bilingual editorial templates available from AI Academy → Content templates.
- Existing light/dark theme support and responsive layouts.

## Authoring syntax

### Callouts

Use a blockquote directive. The first line is the callout type; following quoted lines form its body.

    > [!DEFINITION] Retrieval-Augmented Generation
    > A pattern that retrieves relevant source material before generating an answer.

Supported types: \x60NOTE\x60, \x60TIP\x60, \x60IMPORTANT\x60, \x60WARNING\x60, \x60CAUTION\x60, \x60DEFINITION\x60, \x60EXAMPLE\x60, \x60ERROR\x60, \x60TASK\x60 and \x60ACCEPTANCE\x60.

Lists and task checkboxes are supported inside callout bodies.

### Interactive diagrams

Use a \x60mermaid\x60 fenced block with the supported linear flowchart subset:

\x60\x60\x60mermaid
flowchart LR
A[Input] --> B[Process]
B[Process] --> C[Verified result]
\x60\x60\x60

Directions: \x60LR\x60, \x60RL\x60, \x60TB\x60, \x60TD\x60 and \x60BT\x60. Node declarations use \x60ID[Label]\x60; directed connections use \x60-->\x60. Nodes can be selected by mouse, keyboard or the list below the diagram.

This is a deliberately small, dependency-free flowchart subset, not full Mermaid compatibility. Unsupported diagram syntax is shown as a readable fallback instead of being silently discarded.

### Table of contents and reading position

Headings in lesson Markdown receive stable section IDs. The reader builds its table of contents from those headings, highlights the current section and updates the reading progress bar. The scroll position is stored in browser \x60localStorage\x60 under a key scoped to locale and lesson ID. It does not write reading telemetry to the backend.

### Editorial template library

Open **AI Academy → Content templates**. Choose one of the seven bilingual templates and copy its Markdown into the relevant authoring workflow:

1. Course
2. Learning module
3. Lesson
4. Article
5. Research brief
6. Technical document
7. Practical assignment

The template registry is exposed as \x60window.AMSTemplates.list(locale)\x60 and \x60window.AMSTemplates.get(id, locale)\x60. Templates are starter structures, not automatic course publication or database authoring.

## Compatibility and data safety

- No changes to PostgreSQL tables, course IDs, lesson IDs or progress records. Academy lessons are presented as one integrated curriculum rather than separate foundation/advanced versions.
- Reading position remains browser-local; completion progress uses one record per lesson. Existing completion in either legacy version is treated as completed in the unified course.
- Existing Markdown content remains valid. New callouts and diagrams are opt-in syntax.
- The renderer escapes text and validates image/link URL schemes before output.
- No third-party runtime library, CDN, analytics or external service is required.

## Verification

From the repository root:

    python3 -m unittest discover -s tests

The browser-side renderer and template registry should also be syntax-checked. Verify representative lesson content in both locales and both theme modes, including a diagram, nested callout list, table, code block and long lesson scroll restoration.
