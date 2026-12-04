# RAG / Agent Prototype

**Status:** Offline MVP verified; live OpenAI provider execution remains unverified.

## 1. Overview

This is an offline-first, provider-neutral RAG and bounded-agent prototype. Its MVP covers UTF-8 text/Markdown ingestion, overlapping chunking with source metadata, embedding and retrieval, bounded-context answer generation, source-ID citation checks, abstention, deterministic retrieval evaluation, and an application-owned allow-listed tool registry.

The local path uses deterministic feature hashing and an in-memory vector store. It is suitable for repeatable development and tests, not semantic-quality or persistent production retrieval.

## 2. Technology stack and prerequisites

- Python 3.10 or newer.
- Runtime: Python standard library only.
- Development/test dependency: `pytest` (pinned in `requirements.txt`).
- Optional live provider: an OpenAI API key and network access. No SDK is required; the adapters use Python's standard-library HTTP client.

No database, Docker service, or external process is required for the offline path.

## 3. Architecture and project structure

```text
Source text / Markdown
        |
        v
  Text loader + metadata
        |
        v
  Chunker (overlap + offsets)
        |
        v
 Embedding provider ------> In-memory vector store
        |                            |
        +---- query embedding         v
                                Vector retrieval
                                      |
                                      v
                           Bounded source context
                                      |
                                      v
                         Answer provider + citation check
                                      |
                               Answer / abstain

Agent query --> allow-listed ToolRegistry --> at most one approved tool
```

- `rag_ingestion.py`: source loading, chunking, embedding interfaces/adapters, in-memory store, and vector retrieval.
- `rag_generation.py`: provider interface, OpenAI chat adapter, bounded prompt construction, citation allow-list checks, and abstention.
- `rag_agent.py`: original lexical retriever and bounded `RagAgent`/`ToolRegistry` implementation.
- `rag_evaluation.py` and `evaluation_cases.json`: fixed retrieval evaluation data and Precision@K, Recall@K, and MRR calculations.
- `demo.py`: offline retrieval demo and opt-in live provider demo.
- `test_rag_generation.py` and `tests/`: generation, ingestion, evaluation, and agent tests.

The ingestion pipeline stores data only in the current process. The request flow is ingest -> chunk -> embed -> store -> retrieve -> assemble bounded context -> generate -> validate cited source IDs.

## 4. Installation

Run these commands from this project directory (`projects/rag-agent-prototype`):

```bash
python --version
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the test dependency:

```bash
python -m pip install -r requirements.txt
```

The runtime modules themselves use only the Python standard library. The virtual environment is local to this project; it does not depend on another project's environment.

## 5. Configuration

The offline path needs no environment variables and no `.env` file.

Live OpenAI providers read:

| Variable | Required for | Default |
| --- | --- | --- |
| `OPENAI_API_KEY` | Live embeddings and live answer generation | No default; required in live mode |
| `OPENAI_EMBEDDING_MODEL` | Live embeddings | `text-embedding-3-small` |
| `OPENAI_CHAT_MODEL` | Live answer generation | `gpt-4o-mini` |

Set the key in your shell or secret manager; do not commit it or put it in sample files. Provider constructors also accept an explicit API key, model, and positive timeout. The current demo uses the provider defaults and does not expose a timeout environment variable.

## 6. Data and persistence lifecycle

There is no database or migration step. The demo constructs its sample documents in memory and builds a fresh vector store each time it runs. The store is discarded when the process exits. For a repeatable clean run, stop and rerun the demo; no reset command is necessary.

To ingest your own text or Markdown file from Python, use `load_text_file(path)` and pass the resulting `SourceDocument` to `DocumentIngestionPipeline`. The file path is resolved relative to the process working directory unless an absolute path is supplied.

## 7. Run the project

From this project directory:

```bash
python demo.py
```

Expected output begins with `Offline retrieval demo (feature hashing; not semantic embeddings).` and prints retrieved passages with `[source:...]` identifiers. The offline mode intentionally demonstrates retrieval only; it does not pretend a local hashing algorithm is an LLM.

For live embeddings and answer generation:

```bash
# Set OPENAI_API_KEY in the current shell first.
python demo.py --live --question "What does a RAG pipeline separate?"
```

This makes remote API requests and may incur provider charges. Stop the process with `Ctrl+C` if running an interactive invocation; the supplied demo exits after printing its result.

The original lexical agent example is also runnable:

```bash
python rag_agent.py
```

## 8. Usage and bounded agent example

The original agent uses an application-owned tool registry. Tool names are allow-listed, required arguments are validated and length-bounded, and no more than one approved tool is executed per request. It is not an unrestricted model-driven tool loop.

Example from this directory:

```bash
python -c "from rag_agent import build_demo_agent; print(build_demo_agent().run('status retrieval-service'))"
```

For the retrieval/generation API, construct `SourceDocument` objects, ingest them through `DocumentIngestionPipeline`, call `VectorRetriever.search(question)`, then pass the results to `GroundedAnswerGenerator(provider).generate(question, results)`. The result contains `answer`, `source_ids`, and `abstained`. Empty/insufficient retrieval or missing/unknown citations returns an abstention instead of a supported answer.

## 9. Tests and evaluation

From this project directory, run the complete offline suite:

```bash
python -m pytest -q
```

The suite includes ingestion/chunk metadata, empty input, embedding and vector-store validation, retrieval, provider request parsing/failures using mocked HTTP responses, citation validation, bounded context/source selection, abstention, tool allow-listing, and deterministic retrieval evaluation. Tests do not call a live provider and need no credentials or network.

The versioned evaluation cases are loaded by `tests/test_rag_evaluation.py`; the test asserts deterministic Precision@K, Recall@K, and MRR results. Run only that evaluation test with:

```bash
python -m pytest tests/test_rag_evaluation.py -q
```

## 10. Repeatable offline demonstration

1. Change into `projects/rag-agent-prototype`.
2. Create and activate the project virtual environment, then install `requirements.txt`.
3. Run `python demo.py`.
4. Confirm that the output labels the feature-hashing mode as offline and prints retrieved sample passages with source IDs.
5. Run `python -m pytest -q`; the evaluation, citation, abstention, and bounded-tool behaviours are exercised without credentials.
6. Rerun `python demo.py` for a clean in-memory state. No persistent data needs deleting.

The offline CLI demonstrates ingestion and retrieval. Grounded answer generation and abstention are covered by deterministic provider-double tests; live answer generation is an optional external-provider path.

## 11. Architectural decisions and trade-offs

- Provider interfaces keep retrieval and generation independent of a particular model vendor.
- Feature hashing makes the offline path deterministic and dependency-free, but it is not a semantic embedding model.
- The in-memory vector store keeps the MVP simple and fast to reset, but loses all indexed data at process exit and is not shared across workers.
- Context size and source count are bounded before generation. Citation IDs are accepted only when they belong to sources actually included in the prompt.
- Citation validation checks source membership, not sentence-level entailment. A cited source may still fail to support a particular claim.
- Tool execution remains deterministic and application-owned to avoid exposing arbitrary execution to model output.

## 12. Limitations and external integrations

- Live OpenAI embedding and chat requests were not run as part of the offline test suite; they require credentials, network access, and may incur cost.
- Local feature hashing is a deterministic fallback, not semantic retrieval.
- Vector data is in-memory and non-persistent; no vector database, tenant isolation, or document-format parsing beyond UTF-8 text/Markdown is included.
- Prompt instructions treat retrieved text as untrusted, but prompting alone cannot eliminate prompt injection.
- Source-ID citation validation does not prove semantic faithfulness.
- The offline CLI does not generate an answer; answer generation/abstention is verified with deterministic test doubles, while the live provider path is opt-in.
- Token usage, latency, cost telemetry, production indexing, and multi-instance operation are outside this MVP.
