---
role: One-sentence capability summary per source, mirroring SOURCES.md
updated: 2026-11-28
verified: never
author: Achilleas Voutsas
version: 0.9.1
---

# Source Catalogue

What each source in the workbench gives you: one line per entry, in the same order as the register. [`SOURCES.md`](SOURCES.md) decides what belongs here — this file says what it's for. The two stay entry-for-entry identical, so a source added there needs a line added here.

See [`README.md`](README.md) for the project as a whole and the role of every other file in it.

## The layer model

Sources are grouped by the architecture layer they feed, not by technology. **Layers 1–4 are inputs; layer 5 is the per-project output** the workbench exists to produce. The cross-cutting aspects sit outside the layer model deliberately — agent working practice governs how the *agent* works rather than how the *system* is built, and workstation tooling serves this repo only.

See [`SOURCES.md`](SOURCES.md) for the full layer definitions, register conventions, and the collection backlog of gaps not yet sourced.

---

## 1. Business domain

* [DDD Reference](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) — Eric Evans' condensed reference of Domain-Driven Design patterns, building blocks, and strategic-design vocabulary.
* [EventStorming](https://www.eventstorming.com/) — Alberto Brandolini's workshop method for discovering a domain through domain events, commands, actors and policies.
* [User Story Mapping](https://jpattonassociates.com/story-mapping/) — Jeff Patton's practice of arranging user stories along the user's journey to plan releases.
* [INVEST in Good Stories, and SMART Tasks](https://xp123.com/invest-in-good-stories-and-smart-tasks/) — Bill Wake's checklist for well-formed user stories: independent, negotiable, valuable, estimable, small, testable.
* [EARS](https://alistairmavin.com/ears/) — Easy Approach to Requirements Syntax: five sentence templates for unambiguous, testable requirements.
* [Gherkin Reference](https://cucumber.io/docs/gherkin/reference/) — Given/When/Then syntax for executable BDD acceptance criteria.
* [Ardoq Business Capability Modeling](https://www.ardoq.com/knowledge-hub/business-capability-modeling) — Vendor guide to business capability models: a four-step method (needs, required, current, linked applications) and modelling do's and don'ts.

*See also:* Rozanski & Woods Viewpoint Catalogue — Context and Functional viewpoints (§2).

## 2. Solution architecture

* [Rozanski & Woods Viewpoint Catalogue](https://www.viewpoints-and-perspectives.info/home/viewpoints/) — Canonical catalogue of six viewpoints for describing software architecture from multiple stakeholder angles.
* [Architecture Decision Records](https://github.com/adr/madr) — MADR template system for documenting architectural decisions in structured, version-controlled Markdown.
* [SOLID Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) — Uncle Bob revisits whether SOLID principles still hold value in modern software design.
* [plantuml](https://plantuml.com/component-diagram) — Generates UML and other diagrams from a simple text-based description language.
* [C4 model](https://c4model.com/) — Simon Brown's hierarchical notation for software architecture: context, containers, components, code.
* [ISO-IEC-IEEE 42010](http://www.iso-architecture.org/42010/) — The international standard's conceptual model for architecture descriptions: stakeholders, concerns, viewpoints, views.
* [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — Language-neutral standard for describing HTTP APIs as machine-readable interface contracts.
* [ArchiMate](https://www.opengroup.org/archimate-forum/archimate-overview) — The Open Group's enterprise-architecture modelling language: motivation, strategy, business, application and technology elements and their relationships.
* [ArchiMate 101](https://archimate-community.pages.opengroup.org/workgroups/archimate-101/) — Community-written CC BY-SA introduction to ArchiMate: language, viewpoints, modelling practice, a sample viewpoint library and the Archi tool.
* [draw.io ArchiMate 3.2 shape library](https://raw.githubusercontent.com/jgraph/drawio/dev/src/main/webapp/js/diagramly/sidebar/Sidebar-ArchiMate3.js) — draw.io's ArchiMate 3.2 palette source: the shape styles for every element and relationship; Apache 2.0.

*See also:* DDD Reference — strategic design and bounded contexts (§1).

## 3. Data architecture

* [dbml](https://dbml.dbdiagram.io/home/) — Database Markup Language for defining and visualizing schemas as code.
* [postgres](https://www.postgresql.org/docs/current/index.html) — Full-featured, open-source relational database management system.
* [duckdb](https://duckdb.org/docs/current/) — Embedded, in-process analytical (OLAP) SQL database for fast local data analysis.
* [SQLAlchemy](https://docs.sqlalchemy.org/en/20/tutorial/index.html#unified-tutorial) — Python SQL toolkit and Object-Relational Mapper for database access.
* [SQLModel](https://github.com/fastapi/sqlmodel) — Combines SQLAlchemy and Pydantic to define database models with type-safe validation.
* [pandas](https://pandas.pydata.org/docs/user_guide/index.html) — Data manipulation and analysis library built around DataFrame structures.

*See also:* DDD Reference — aggregates, repositories, and persistence boundaries (§1).

## 4. Technical architecture

### Software Development Lifecycle practices

#### AI SDLC

* [Google - The new SDLC with vibe coding](https://www.kaggle.com/whitepaper-the-new-sdlc-with-vibe-coding) — Google whitepaper on moving from vibe coding to agentic engineering across each SDLC phase.
* [Addy Osmani - The New Software Lifecycle](https://addyosmani.com/blog/new-sdlc-vibe-coding/) — Co-author's post on the whitepaper's key ideas: specification, verification and the harness around coding agents.

#### Source code versioning

* [Semantic Versioning](https://semver.org/) — Specification for MAJOR.MINOR.PATCH version numbers and the compatibility promise each increment signals.
* [Git](https://git-scm.com/docs) — Reference documentation for every git command, plus guides and the Pro Git book.
* [git-cliff](https://git-cliff.org/docs/) — Changelog generator that builds release notes from conventional commits, configured by `cliff.toml`.

### Experimentation stack

#### Backend and API

* [FastAPI](https://fastapi.tiangolo.com/tutorial/) — High-performance Python web framework for building APIs with automatic docs and validation.
* [Pydantic](https://pydantic.dev/docs/validation/latest/get-started/) — Data validation and settings management using Python type annotations.
* [FastMCP](https://gofastmcp.com/servers/server) — Python framework for building and deploying Model Context Protocol (MCP) servers.
* [yaml](https://pyyaml.org/wiki/PyYAMLDocumentation) — PyYAML library for parsing and emitting YAML in Python.
* [pymupdf](https://github.com/pymupdf/pymupdf) — Python library for fast PDF parsing, rendering, and text/image extraction.

#### Frontend

* [vue](https://vuejs.org/guide/quick-start.html) — Progressive JavaScript framework for building reactive user interfaces.
* [vite](https://vite.dev/guide/) — Fast frontend build tool and dev server with instant hot module replacement.
* [tailwindcss](https://tailwindcss.com/docs/installation/using-vite) — Utility-first CSS framework for building custom designs directly in markup.
* [streamlit](https://docs.streamlit.io/) — Turns Python scripts into interactive web apps and data dashboards with minimal code.
* [Reveal.js](https://revealjs.com/) — HTML presentation framework the workbench uses for slide decks, stored locally under docs/html-presentations/vendor/.

#### Testing

* [PyTest](https://docs.pytest.org/en/stable/) — Feature-rich Python testing framework with fixtures and plugin ecosystem.

#### Quality gates

##### Python

* [uv](https://docs.astral.sh/uv/getting-started/) — Fast, all-in-one Python package and project manager replacing pip and virtualenv.
* [ruff](https://docs.astral.sh/ruff/) — Extremely fast Python linter and code formatter.
* [bandit](https://bandit.readthedocs.io/en/latest/) — Static analysis tool for finding common security issues in Python code.
* [radon](https://radon.readthedocs.io/en/latest/) — Computes Python code metrics like cyclomatic complexity and maintainability index.

##### JavaScript/TypeScript

* [oxlint](https://oxc.rs/docs/guide/usage/linter) — Rust-based, extremely fast linter for JavaScript and TypeScript.
* [oxfmt](https://oxc.rs/docs/guide/usage/formatter) — Rust-based, extremely fast code formatter for JavaScript and TypeScript.
* [retire.js](https://retirejs.github.io/retire.js/) — Scans JavaScript dependencies for known security vulnerabilities.
* [plato](https://github.com/es-analysis/plato) — Generates visual JavaScript source code complexity and quality reports.

##### Cross-platform

* [opengrep](https://github.com/opengrep/opengrep) — Ultra-fast semantic grep for finding vulnerability patterns across 30+ languages.

---

### Enterprise stack

#### Back end

* [Java](https://dev.java/learn/) — Oracle's official Java learning portal, from setting up the JDK to writing and running first applications.
* [Spring Boot](https://docs.spring.io/spring-boot/index.html) — Creates stand-alone, production-grade Spring-based Java applications with opinionated defaults and minimal configuration.

#### Front end

* [Angular](https://angular.dev/overview) — Google's web development framework for building modern apps, documented with overviews and in-browser tutorials.
* [TypeScript](https://www.typescriptlang.org/docs/) — Microsoft's official TypeScript documentation: introductions by background, everyday guides, and how it models JavaScript modules.

#### Build tools

* [Maven](https://maven.apache.org/guides/getting-started/index.html) — Apache Maven's getting-started cookbook: set up, compile, test, package JARs, manage dependencies, and deploy Java projects.

#### Testing

##### Java / Spring Boot

* [JUnit](https://docs.junit.org/current/user-guide/) — The JUnit User Guide: reference documentation for writing tests, extensions, and test engines in Java.
* [AssertJ](https://assertj.github.io/doc/) — Fluent testing assertions for Java and the JVM, bundled in Spring Boot's test starter.
* [Mockito](https://site.mockito.org/) — Mocking framework for Java unit tests, bundled in Spring Boot's test starter.
* [Spring Boot Testing](https://docs.spring.io/spring-boot/reference/testing/index.html) — Spring Boot's utilities and annotations for testing applications, from test-scope dependencies to integration test support.
* [Testcontainers](https://java.testcontainers.org/) — Java library giving JUnit tests lightweight, throwaway instances of common databases, Selenium browsers, and more.

##### Angular / TypeScript

* [Angular Testing](https://angular.dev/guide/testing) — Angular's official testing guide, covering the Vitest-based default setup for new Angular CLI projects.
* [Vitest](https://vitest.dev/guide/) — Next-generation testing framework powered by Vite; the default unit-test runner for new Angular projects.

*See also:* playwright for end-to-end browser testing (Cross-cutting aspects → 2. Workstation tooling).

#### Quality gates

##### Java / Spring Boot

* [Checkstyle](https://checkstyle.org/) — Checks Java source against configurable rules for naming, imports, formatting, Javadoc, and class design.
* [SpotBugs](https://spotbugs.readthedocs.io/en/latest/introduction.html) — Finds likely errors in Java programs by detecting known bug patterns.
* [JaCoCo](https://www.jacoco.org/jacoco/trunk/doc/) — Java code coverage library with coverage counters and ready-to-use tools for measuring test coverage.
* [OWASP Dependency-Check](https://owasp.org/projects/dependency-check) — Software composition analysis tool checking project dependencies for known, publicly disclosed vulnerabilities.

##### Angular / TypeScript

* [angular-eslint](https://github.com/angular-eslint/angular-eslint) — Monorepo of tooling that enables ESLint to lint Angular projects.
* [typescript-eslint](https://typescript-eslint.io/getting-started/) — Enables ESLint to lint TypeScript, including rules that use type information.
* [Prettier](https://prettier.io/docs/) — Opinionated code formatter supporting TypeScript, Angular, HTML, CSS, JSON, and more.

*See also:* opengrep and retire.js (Experimentation stack → Quality gates).

### LLM and agent stack

* [Pydantic AI](https://pydantic.dev/docs/ai/overview/) — Model-agnostic Python agent framework for building type-safe, production-grade generative AI applications.
* [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) — LangChain's framework for building stateful, graph-based multi-step agent workflows.
* [LiteLLM](https://docs.litellm.ai/docs/proxy/docker_quick_start) — Unified proxy/SDK for calling 100+ LLM provider APIs through a single OpenAI-compatible interface.
* [DeepEval](https://deepeval.com/docs/introduction) — Open-source unit-testing framework for evaluating and benchmarking LLM application outputs.
* [langfuse](https://langfuse.com/docs/observability/sdk/overview) — Observability and tracing platform for debugging and monitoring LLM applications.
* [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) — How MCP clients, servers and transports fit together, and what resources, tools and prompts each are.
* [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) — The canonical tutorial for building an MCP server, from tool definitions to transport.
* [MCP specification](https://modelcontextprotocol.io/specification) — The protocol specification: versions, base protocol, and the client and server feature surface.

## 5. Implementation architecture

### Method

* [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) — Martin Fowler compares three spec-driven development tools and their approaches.
* [spec-kit](https://github.com/github/spec-kit) — GitHub's toolkit for spec-driven development: constitution, specification, plan and tasks as staged artefacts.
* [Kiro Specs](https://kiro.dev/docs/specs/) — Kiro's spec workflow: requirements in EARS notation, a design document and an implementation task list.

---

## Cross-cutting aspects

### 1. Agent working practice

* [DPACT - A Framework for Identity, Accountability, and Task-Scoped Authority in Autonomous AI Agent Systems](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7307799) — Framework for establishing agent identity, accountability, and task-scoped authority in autonomous AI systems.
* [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — Karpathy's pattern for LLM-maintained knowledge bases layering raw sources, an evolving wiki, and a governing schema.
* [Agent Skills](https://agentskills.io/home) — Open standard for packaging reusable, on-demand agent capabilities as portable `SKILL.md` folders.
* [Agent Skills specification](https://agentskills.io/specification) — The `SKILL.md` format: required frontmatter fields, directory layout, and progressive-disclosure rules for portable skills.
* [The new rules of context engineering for Claude 5 generation models](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) — Anthropic on why newer models need fewer explicit constraints, cutting Claude Code's system prompt over 80%.
* [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) — Anthropic on agent memory components, evaluated, and on "dreaming": offline review of transcripts to reorganise and correct memory.
* [Writing effective tools for agents — with agents](https://www.anthropic.com/research/writing-tools-for-agents) — Anthropic's guide to designing agent-friendly tool interfaces, refined using agents themselves.
* [Using Claude Code: The unreasonable effectiveness of HTML](https://claude.com/blog/using-claude-code-the-unreasonable-effectiveness-of-html) — Claude blog post on HTML as a surprisingly versatile agent output and interaction format.
* [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — Anthropic's SDK for building custom agents programmatically on Claude Code's harness, in Python and TypeScript.
* [Claude Code hooks reference](https://code.claude.com/docs/en/hooks) — Lifecycle hook events, matchers and input/output schema for enforcing rules deterministically rather than by prompt.
* [AGENTS.md](https://agents.md/) — Open standard for the agent instruction file, with its format and the tools that read it.
* [Using hooks with GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/use-hooks) — Copilot CLI's hook events, configuration and payloads for running commands automatically around tool use.
* [Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) — How Copilot CLI discovers and loads `SKILL.md` folders, and where they must live.
* [About customizing GitHub Copilot responses](https://docs.github.com/en/copilot/concepts/prompting/response-customization) — How Copilot loads AGENTS.md and custom instructions across its CLI, IDE and web surfaces.
* [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — Anthropic's guide to working effectively with Claude Code: instruction files, workflows, tooling and context discipline.
* [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — Anthropic's prompting techniques for current Claude models: clarity, examples, structure, tool use and agentic work.
* [OpenAI prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering?api-mode=responses) — OpenAI's guide to prompting its models through the Responses API: instructions, roles, examples and context.
* [Extend Claude with skills](https://code.claude.com/docs/en/skills) — How Claude Code discovers and loads skills, and where `SKILL.md` folders live.
* [Claude Code plugins overview](https://code.claude.com/docs/en/plugins) — Packaging skills, agents, hooks and MCP servers as installable plugins, distributed through marketplaces.
* [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — When to use CLAUDE.md, skills, subagents, hooks, MCP or plugins, and how each loads into context.
* [How Claude remembers your project](https://code.claude.com/docs/en/memory) — How Claude Code loads CLAUDE.md, AGENTS.md and rules files, and keeps auto memory between sessions.
* [Create custom subagents](https://code.claude.com/docs/en/sub-agents) — Defining Claude Code subagents with their own prompt, tools and context window for delegated tasks.
* [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals) — Writing eval cases for a Claude Code plugin and grading runs against a no-plugin baseline.
* [About GitHub Copilot plugins](https://docs.github.com/en/copilot/concepts/agents/about-plugins) — Copilot's own plugin manifest, marketplace and install-source formats.
* [Langfuse Claude Code Observability Plugin](https://github.com/langfuse/Claude-Observability-Plugin) — Claude Code marketplace plugin that traces session telemetry into Langfuse via a hook.
* [Langfuse GitHub Copilot integration](https://langfuse.com/integrations/developer-tools/github-copilot) — Wiring Copilot's built-in OpenTelemetry export to Langfuse's OTLP ingestion endpoint.
* [Langfuse Kiro integration](https://langfuse.com/integrations/developer-tools/kiro) — Kiro IDE hooks that send tool-use and agent-session traces to Langfuse.
* [ASD-STE100](https://www.asd-ste100.org/) — Simplified Technical English: the aerospace controlled-language standard for unambiguous technical writing, free from ASD.
* [ASD-STE100 skill](https://github.com/danyuchn/asd-ste100-skill) — Claude Code plugin rewriting agent-facing English into STE, with a stdlib-only structural linter.

#### Background and legacy material

* [Context Engineering for AI Agents: Memory vs. Compaction vs. Tool Clearing](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools) — Anthropic cookbook comparing strategies for managing long-running agent context windows.
* [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) — Anthropic engineering guide on curating and structuring what agents keep in context.

### 2. Workstation tooling

Tools and MCP servers used to ingest and process sources into this repo. An entry records a route, not a live install.

#### CLI tools

See [`workstation/cli/README.md`](workstation/cli/README.md) for the `command → product → folder` map. Each tool below has its own folder at `workstation/cli/<tool>/` holding the install commands, a quick start, and the packaging traps worth knowing before you run it.

* [scoop](https://scoop.sh/) — Command-line installer and package manager for Windows.
* [brew](https://brew.sh/) — Command-line package manager for macOS, Linux, and WSL.
* [playwright](https://playwright.dev/docs/intro) — Browser automation library for testing, scraping, and driving web pages programmatically.
* [pandoc](https://github.com/jgm/pandoc) — Universal document converter supporting dozens of markup and file formats.
* [docling](https://github.com/docling-project/docling) — Converts PDFs, Office docs, and more into structured, LLM-ready formats.
* [magick](https://github.com/imagemagick/imagemagick) — Command-line toolkit for creating, editing, and converting images.
* [defuddle](https://github.com/kepano/defuddle) — Extracts clean, readable article content from cluttered web pages.
* [tesseract](https://github.com/tesseract-ocr/tesseract) — Open-source OCR engine for extracting text from images.
* [poppler](https://poppler.freedesktop.org/) — PDF rendering library whose utilities extract a PDF's text, with or without positions and fonts.
* [sem-cli](https://github.com/ataraxy-labs/sem) — Semantic, entity-level version control providing diffs, blame, and impact analysis across many languages.
* [weasyprint](https://github.com/Kozea/WeasyPrint) — Renders HTML and CSS into PDF documents.
* [dbml-cli](https://dbml.dbdiagram.io/cli/#prerequisites) — Command-line converter between DBML schema files and SQL DDL in both directions.
* [plantuml-cli](https://plantuml.com/command-line) — Runs PlantUML from the terminal to render diagram sources into images.
* [mermaid-cli](https://github.com/mermaid-js/mermaid-cli) — Renders Mermaid diagram definitions into SVG, PNG, or PDF from the command line.
* [d2-cli](https://d2lang.com/tour/install/) — Renders D2 diagram scripts into SVG, PNG, PDF, and other formats from the terminal.
* [typst](https://github.com/typst/typst) — Markup-based typesetting system; the PDF engine pandoc uses here in place of LaTeX.
* [databricks-cli](https://docs.databricks.com/aws/en/dev-tools/cli/install) — Databricks' Go CLI; holds the OAuth login and issues tokens for the Genie MCP server.
* [unity-gateway](https://github.com/databricks/unity-gateway) — Databricks' `ug` CLI; runs coding agents through AI Gateway and registers Databricks MCP servers.
* [jq](https://jqlang.org/manual/) — Lightweight command-line JSON processor used by Claude’s Databricks MCP token-header helper.
* [confluence-sync-md](https://dev.azure.com/euemadev/EA/_git/confluence-sync-md) — Publishes Markdown to Confluence Cloud with md2conf and exports pages back with cme.
* [psql](https://www.postgresql.org/docs/current/app-psql.html) — PostgreSQL's interactive terminal; runs SQL scripts against PostgreSQL and Databricks Lakebase, and is what `databricks psql` starts.
* [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) — Configuration-driven Markdown/CommonMark linter with autofix, built to pair with the markdownlint VS Code extension.

#### MCP servers

Third-party MCP servers configured into this machine's agent clients. Each has a folder at [`workstation/mcp/`](workstation/mcp/README.md) holding its setup and ingested page.

**Remote** — hosted by the vendor or by your own deployment; the client only registers the endpoint.

* [ado-remote-mcp](https://learn.microsoft.com/en-us/azure/devops/mcp-server/remote-mcp-server) — Microsoft's hosted Azure DevOps MCP Server; org-scoped Entra OAuth over HTTP, no local install.
* [atlassian-mcp](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/) — Atlassian's hosted v2 MCP server; OAuth access to Confluence, Jira, Bitbucket, Loom, and other connected products.
* [databricks-mcp](https://learn.microsoft.com/en-us/azure/databricks/agents/mcp-tools/managed-mcp) — Azure Databricks' hosted MCP servers (Genie, AI Search, SQL, sandbox), authenticated through the Databricks CLI login.
* [fabric-mcp-overview](https://learn.microsoft.com/en-us/rest/api/fabric/articles/mcp-servers/fabric-mcp-servers-list) — Microsoft's table of every Fabric MCP server, remote or local, with its use and setup page.
* [fabric-iq-mcp](https://learn.microsoft.com/en-us/fabric/iq/connectors/fabric-iq-mcp) — Fabric IQ remote server: discover reports and query data across Fabric from an agent.
* [fabric-ontology-mcp](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-mcp-server) — Remote server giving agents an ontology's business entities, relationships and definitions; preview.
* [fabric-warehouse-mcp](https://learn.microsoft.com/en-us/fabric/data-warehouse/data-warehouse-mcp-server) — Remote server running T-SQL against a Fabric warehouse or SQL analytics endpoint.
* [fabric-data-agent-mcp](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-mcp-server) — A published Fabric data agent exposed as an MCP server, answering from its data sources.
* [powerbi-remote-mcp](https://learn.microsoft.com/en-us/power-bi/developer/mcp/remote-mcp-server-get-started) — Remote Power BI server querying existing semantic models with DAX.

**Local** — runs on this machine; its `setup.md` carries the install route as well as the registration.

* [drawio-mcp](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/) — Official draw.io MCP server; opens generated XML, CSV, or Mermaid diagrams in the draw.io editor.
* [fabric-onelake-mcp](https://learn.microsoft.com/en-us/fabric/onelake/onelake-local-mcp) — Local MCP route letting AI agents work with OneLake data.
* [powerbi-modeling-mcp](https://github.com/microsoft/powerbi-modeling-mcp) — Local server creating, editing and validating Power BI semantic models.
* [sql-mcp-server](https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/overview) — Data API builder's SQL MCP Server: permissioned tools over SQL databases, run locally through the `dab` CLI.
* [cosmos-db-shell-mcp](https://learn.microsoft.com/en-us/azure/cosmos-db/shell/model-context-protocol-setup) — Azure Cosmos DB Shell's built-in MCP server, listening on localhost.
