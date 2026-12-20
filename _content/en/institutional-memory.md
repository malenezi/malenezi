---
title: Your AI Models Will Change. Your Institutional Memory Should Survive.
slug: institutional-memory
language: en
type: cornerstone
theme: AI Strategy & Transformation
collection: institutional-memory-and-ai-sovereignty
evidence: practitioner-analysis
first_published: 2026-10-09
original_venue: Medium
original_url: https://medium.com/@malenezi/your-ai-models-will-change-your-institutional-memory-should-survive-022b1f868ec3
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: Designing sovereign graph memory with separation of concerns, governed writes, and portable context.
---

*Designing sovereign graph memory with separation of concerns, governed writes, and portable context.*

An organization builds an AI assistant over its training catalog. The assistant answers questions, remembers conversations, and recommends programs. Six months later, the organization adopts a stronger model.

The inference endpoint changes in an afternoon. The memory migration takes weeks.

Entity identifiers are buried in agent state. Important relationships exist only inside summaries. Access rules live in prompts. Nobody can reliably reconstruct which source supported a recommendation — or what the system believed before a curriculum changed.

This hypothetical failure exposes an architectural problem: organizational knowledge has become coupled to the software that happens to consume it.

Separation of concerns offers a more durable design. Give memory, retrieval, context assembly, model execution, and governance explicit responsibilities and contracts. Then allow each to evolve on its own schedule.

The central principle is straightforward:

> The organization owns the memory. Each model receives an authorized, temporary view of it.

This article develops that principle into a reference architecture for sovereign AI systems using locally deployable language models. The architecture is a design proposal; the projects linked throughout are implementation references, not evidence that the complete design has been benchmarked.

## Begin with three different lifecycles

**Memory** persists across tasks. It includes source records, assertions, events, approved procedures, and their histories.

**Context** exists for a particular task or invocation. It selects evidence from memory, applies authorization and temporal constraints, and packages the result for a model.

**Model execution** consumes that context to produce an answer, classification, extraction, or proposed action.

These lifecycles imply different ownership rules. Replacing a model should not redefine an entity. Ending a conversation should not erase an approved organizational fact. Revoking access must affect future context construction even when the underlying memory remains valid.

Conversation logs can be evidence, but they are not automatically authoritative knowledge. A generated summary should retain its source links and verification status. A model’s confident restatement does not create independent corroboration.

Sovereignty follows from enforceable control over these lifecycles: where information is processed, who may access it, how it changes, and how it can be exported or deleted. Local inference is one part of that control.

## Design two paths around one governed memory

The architecture needs a write path and a read path with different permissions.

The write path transforms source material into **proposed assertions**. A memory service validates those proposals before committing them. The read path constructs an authorized evidence set and passes it to a model adapter.

*Figure 1. Separate write and read paths around durable memory. Each box is a logical responsibility; the design can begin as a modular monolith. Original diagram.*

Six responsibilities establish useful boundaries:

- **Ingestion** parses sources and proposes entities, assertions, and source references.
- **Memory semantics** owns identity resolution, relationship meaning, temporal validity, contradiction handling, and assertion state transitions.
- **Persistence** stores authoritative records and serves explicitly supported query operations.
- **Retrieval** finds candidate evidence through lexical, vector, graph, and temporal queries.
- **Context assembly** selects and packages evidence within the target model’s constraints.
- **Execution adapters** handle inference APIs, chat templates, tool conventions, and output parsing.

Governance applies throughout. A policy decision at the API gateway cannot replace enforcement inside a graph traversal, a background consolidation job, or a model dispatch operation.

Interfaces should express domain operations such as propose_assertion, resolve_entity, search_evidence, and get_history. Exposing an unrestricted database query endpoint to every agent would undo much of this separation.

Storage independence also requires restraint. Different engines offer different transaction, traversal, indexing, and filtering behavior. A repository interface can protect business logic, but it cannot make every database interchangeable at identical cost. Define the required semantics and test each implementation against them.

## Store assertions with evidence and time

A useful graph connects programs, competencies, instructors, initiatives, and outcomes. Its value comes from relationships that can be inspected and reused across applications.

Consider a training program linked to a GPU orchestration competency. The relationship becomes operationally meaningful only when the system can answer: according to which curriculum, valid when, recorded when, and approved by whom?

An illustrative assertion might look like this:

```
{
  "assertion_id": "a-1042",
  "revision": 2,
  "subject": "program-A",
  "predicate": "develops_skill",
  "object": "gpu-orchestration",
  "valid_from": "2026-02-01",
  "valid_to": null,
  "system_from": "2026-03-01T09:00:00Z",
  "system_to": null,
  "source_ref": "curriculum-v4#section-3.2",
  "supersedes": "a-1042@1",
  "verification_status": "approved",
  "tenant_id": "training-authority",
  "classification": "internal",
  "ontology_version": "1.2"
}
```

Two clocks matter here. **Valid time** describes when a claim applies in the world. **System time** describes when a particular version was part of the system’s recorded knowledge.

Suppose a curriculum received on February 10 says a competency became effective on January 1. A correction received on March 1 moves the effective date to February 1. A query about January 20 can now produce different results depending on which recorded state the user requests.

*Figure 2. Bitemporal memory separates when a claim applies from when the system recorded that version. Both historical versions remain available. Original diagram; illustrative dates.*

A single recorded_at field cannot reconstruct these changes if previous versions are overwritten. Preserve system-time intervals or an equivalent replayable revision log. Define interval boundaries explicitly—for example, inclusive starts and exclusive ends—and distinguish an open end from an unknown date.

[Graphiti](https://github.com/getzep/graphiti) provides an implementation reference for temporal graphs, source provenance, and hybrid retrieval. Its existence does not remove the need to define your own authority and correction policies.

Conflicting claims should remain distinguishable until a permitted rule or reviewer resolves them. Recency alone is a poor authority rule: an informal message posted today should not automatically override an approved curriculum.

Extraction confidence, source authority, and verification status should therefore be separate attributes. Combining them into one opaque “trust score” makes decisions harder to explain.

For exchange, a canonical schema can map provenance to [W3C PROV-O](https://www.w3.org/TR/prov-o/) and validate RDF representations with [SHACL](https://www.w3.org/TR/shacl/). These standards support shared representation and structural validation. They do not establish whether a claim is true or who may read it.

## Make writing memory a governed transaction

Extraction models should produce proposals with source locations. The memory service should independently check permissions, schema compatibility, identity matches, temporal consistency, and applicable authority rules.

An accepted proposal creates a versioned assertion and an audit record. A duplicate can be handled idempotently. A contradiction can enter a review queue. An unsupported proposal can be rejected without contaminating the authoritative graph.

This boundary also applies to consolidation and forgetting. Summarizers, maintenance jobs, and agents should use governed mutation APIs. Popularity or graph centrality can influence retrieval priority; neither should independently authorize deletion or certify truth.

Separating authoritative writes from derived indexes introduces a consistency question. If the assertion commits but its embedding update fails, which state does retrieval expose?

A practical design commits the assertion and an outbox event together, then updates derived indexes asynchronously. Retrieval can check candidate IDs and versions against authoritative state before returning evidence. That blocks stale or deleted candidates, although a lagging index may still omit newly added material. Expose index freshness and provide a fallback when read-after-write behavior is required.

This is where separation of concerns becomes operationally useful: every component has a failure boundary and an explicit recovery path.

## Retrieval finds candidates; context assembly makes choices

An enterprise question rarely needs every available retrieval technique.

“Which programs currently teach GPU orchestration?” may require an exact competency match, a temporal filter, and a short graph traversal.

“How did that competency spread across programs, and which initiatives influenced its adoption?” may require historical relationships, multiple hops, and supporting source passages. A connected path can suggest an association; causal claims still need evidence.

Use a retrieval planner to select bounded strategies according to the question. Lexical search helps with identifiers and exact terminology. Vector search helps with semantic variation. Graph traversal follows explicit relationships. Temporal filters determine which versions qualify.

Microsoft’s [GraphRAG query documentation](https://microsoft.github.io/graphrag/query/overview/) illustrates why strategy choice matters: local search combines graph information with source text, global search works across community reports, and DRIFT adds community context to local exploration. These approaches have different costs and fit different questions.

Graph structure is useful when the workload depends on relationships. For straightforward document lookup, a well-tuned lexical and vector baseline may be sufficient. Graph extraction, entity resolution, and summary maintenance must earn their operational cost through evaluation.

Context assembly then deduplicates evidence, preserves relevant disagreements, and chooses what fits. It should preserve source references through compression, because a polished summary without traceable support weakens the answer’s auditability.

Authorization must precede exposure to downstream consumers. Restrict candidate search to authorized partitions or predicates, enforce permissions at every graph expansion, and recheck evidence before dispatch. Filtering only the final answer is too late if a reranker, summarizer, or model has already received restricted material.

Derived summaries require particular care. A summary created from both public and restricted records can reveal restricted information even when its graph node appears harmless. Use policy-compatible source sets, preserve dependency links, and recompute or invalidate the summary when those permissions change.

## Give models a portable evidence contract

A canonical ContextPacket lets retrieval and memory evolve independently from inference backends. Treat it as an application contract, not an existing universal standard.

The packet should carry the task, selected evidence, source references, temporal scope, and response requirements. The server should attach trusted metadata identifying the requesting principal, policy version, and permitted execution destination. A packet is not an authorization token; the service must still enforce access.

*Figure 3. Stable evidence contracts allow model-specific rendering. Token budgeting remains a collaboration between the context assembler and the execution adapter. Original diagram.*

The adapter translates evidence into the target model’s messages and tool conventions. Keep trusted instructions separate from retrieved source content. Documents are evidence to interpret, even when they contain text that looks like an instruction.

Token budgeting belongs across this interface. The assembler decides which evidence has priority; the adapter exposes the correct tokenizer and counts the final rendered request, including chat-template overhead and tool schemas. Reserve capacity for the intended output and any backend-specific overhead. If the request is too large, return it for repacking.

API compatibility alone is insufficient. [vLLM’s serving documentation](https://docs.vllm.ai/en/stable/serving/openai_compatible_server/) describes model chat-template requirements and model-dependent behavior. Maintain a tested capability profile for every deployed model and backend combination.

External clients can access governed memory operations through [MCP](https://modelcontextprotocol.io/specification/2026-07-28). Keep this protocol adapter outside the core domain model. Standardized tool access does not, by itself, standardize your ontology, prove evidence quality, or enforce your institution’s policies.

There is also a critical migration distinction. Changing the **generative model** should leave authoritative memory intact, although answer quality and context selection need reevaluation. Changing the **embedding model** usually requires a new compatible vector index. Version the embedding model, dimensions, preprocessing, and distance metric, and evaluate the new index before cutover.

The portability target is preserved meaning and access rules. Identical answers from different models are not a realistic contract.

## Sovereignty must survive the entire information lifecycle

A deployment can run inference locally while still sending sensitive text to a hosted embedding service, external telemetry collector, or remote backup destination.

Define the permitted processing boundary for every stage: extraction, embedding, reranking, inference, caching, observability, and recovery. Keep encryption keys and administrative authority under the intended owner’s control.

Separate policy decisions from the mechanisms that enforce them. [Open Policy Agent](https://www.openpolicyagent.org/docs) is one reference for that separation. The application still needs enforcement points at writes, searches, traversals, exports, and model dispatch.

Deletion makes the architecture’s dependency model tangible. Removing a source can require invalidating assertions, embeddings, summaries, caches, and saved context packets derived from it. Retain lineage so those dependencies can be found. Define backup expiry and restore procedures that reapply deletions before restored data becomes accessible.

Audit design needs the same precision. Tamper-evident logs help establish accountability, but “immutable forever” is a poor default for every payload. Keep sensitive content out of operational logs where possible and apply explicit retention rules.

Portability should be demonstrated through a restore exercise. Export source artifacts, stable identifiers, assertion history, ontology versions, provenance, policy mappings, and index manifests. Rebuild derived indexes where necessary. A successful file export alone does not prove another implementation can recover the same meaning.

## Start small, then test the boundaries

A practical first implementation can be a modular service with PostgreSQL for authoritative records, a controlled document store, and [pgvector](https://github.com/pgvector/pgvector) for vector retrieval. Add a graph extension or dedicated graph engine when measured traversal requirements justify it. The logical graph model does not require every operation to run in a separate graph database.

Begin with one domain, one ontology, and a limited set of questions. Establish versioned assertions, source lineage, authorization, and deletion behavior before scaling autonomous ingestion. Then add hybrid retrieval, context packing, and a second inference adapter.

Choose deployment components and model artifacts with their actual licenses and operational constraints in view. Locally available weights and open-source software are distinct properties; neither alone establishes sovereignty.

Evaluate the architecture through concrete acceptance tests:

1. **Model replacement:** run identical authorized evidence through two adapters. Memory schemas and access rules remain stable; grounding and task quality are measured separately.
2. **Historical reconstruction:** reproduce both answers in Figure 2 using explicit valid-time and system-time parameters.
3. **Access revocation:** revoke a source permission and verify that traversals, summaries, caches, and newly assembled contexts respect it.
4. **Failure recovery:** interrupt index updates and verify that retries are idempotent and authoritative version checks prevent stale evidence from being returned.
5. **Deletion and restore:** remove a source, trace its derivatives, restore a backup in isolation, and confirm that deletion controls are reapplied.
6. **Adversarial evidence:** insert instruction-like text into a document and test whether tool and policy boundaries continue to hold.

Track retrieval recall, citation support, temporal accuracy, unauthorized disclosure, index freshness, and end-to-end latency independently. A fluent answer can conceal a retrieval failure; a high aggregate score can conceal an access-control defect.

The enduring asset is the institution’s ability to preserve, inspect, govern, and reuse its knowledge. When that asset has its own contracts, models become replaceable participants in a larger system. Better retrieval can arrive without rewriting authority rules. New agents can reuse established evidence. A future model upgrade becomes an evaluation and integration exercise rather than a reconstruction of institutional memory.

That is the practical value of separation of concerns: the organization can improve how it reasons while retaining control over what it knows.
