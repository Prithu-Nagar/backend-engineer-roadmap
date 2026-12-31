# SQL

This directory contains SQL concepts and practical query examples covered throughout the Backend Engineer Roadmap.

The goal is to build strong SQL fundamentals required for backend development, database interaction, performance optimization, data integrity, and technical interviews.

---

## Day 19 — Practical Transactions

Day 19 extends the existing transaction material with practical
business scenarios.

Scenarios include:

- Bank transfers
- Rollback after failure
- SAVEPOINT usage
- Multi-step order creation
- Inventory updates
- Concurrent inventory updates
- SELECT ... FOR UPDATE
- Explicit transaction isolation

File:

`transactions.sql`

The focus is on identifying transaction boundaries around real
business operations rather than treating transactions as isolated SQL syntax.

---

## Completed Topics

- SQL Basics
- Joins
- Aggregate Functions
- Subqueries
- Indexes
- Window Functions
- Common Table Expressions (CTEs)
- Query Optimization
- Transactions
- Transaction control and isolation levels
- Constraints
- Covering indexes
- PostgreSQL `INCLUDE` columns
- Index-only scan concept
- Database Normalization

---

## Day 90 Coverage Status

The repository includes practical material for relational modeling, schema
trade-offs, database scaling, partitioning, read replicas, connection pooling,
migrations, query plans/monitoring, production troubleshooting, security, and
query optimization. These topics have learning files and exercises; coverage
does not imply hands-on operation of a production database cluster.

Use the topic sections below and the Day 83–90 review files as the coverage
index. Further database design and performance work is optional continued
practice, not an unstarted roadmap milestone.

---

# Topics

## SQL Basics

Covers fundamental SQL operations including:

- SELECT
- INSERT
- UPDATE
- DELETE
- WHERE
- ORDER BY
- GROUP BY
- HAVING
- DISTINCT
- LIMIT

**File:** `basics.sql`

---

## Joins

Covers combining data from multiple tables.

Topics include:

- INNER JOIN
- LEFT JOIN
- RIGHT JOIN
- FULL OUTER JOIN
- SELF JOIN

**File:** `joins.sql`

---

## Aggregate Functions

Covers SQL functions used to calculate values across multiple rows.

Examples include:

- COUNT()
- SUM()
- AVG()
- MIN()
- MAX()
- GROUP BY
- HAVING

**File:** `aggregate_functions.sql`

---

## Subqueries

Covers queries nested inside other SQL queries.

Topics include:

- Scalar subqueries
- Subqueries with WHERE
- Subqueries with IN
- Correlated subqueries
- EXISTS

**File:** `subqueries.sql`

---

## Indexes

Indexes improve the performance of database queries by providing a faster way to locate rows.

Topics include:

- Basic indexes
- Unique indexes
- Composite indexes
- Index column order
- EXPLAIN
- EXPLAIN ANALYZE
- Index trade-offs

**File:** `indexes.sql`

---

## Window Functions

Window functions perform calculations across a set of related rows without collapsing them into a single row.

Common examples include:

- ROW_NUMBER()
- RANK()
- DENSE_RANK()
- LAG()
- LEAD()
- PARTITION BY
- ORDER BY

**File:** `window_functions.sql`

---

## Common Table Expressions (CTEs)

CTEs allow complex queries to be broken into named temporary result sets.

Example:

```sql
WITH high_value_orders AS (
    SELECT *
    FROM orders
    WHERE amount > 1000
)
SELECT *
FROM high_value_orders;
```

**File:** `ctes.sql`

---

## Query Optimization

Covers techniques for understanding and improving SQL query performance.

Topics include:

- Selecting only required columns
- Filtering efficiently
- Index usage
- Composite indexes
- EXPLAIN
- EXPLAIN ANALYZE
- Query execution plans
- Avoiding unnecessary scans
- Matching indexes to read patterns

**File:** `query_optimization.sql`

Example patterns include reduced result sets, index-friendly predicates, and using execution plans to confirm where the database is spending time.

---

## Transactions

Transactions allow multiple database operations to be treated as a single unit of work.

Topics include:

- COMMIT
- ROLLBACK
- Atomicity
- Consistency
- Isolation
- Durability
- Transaction boundaries

**File:** `transactions.sql`

---

## Constraints

Constraints enforce data integrity at the database level.

Topics include:

- PRIMARY KEY
- FOREIGN KEY
- UNIQUE
- NOT NULL
- CHECK
- DEFAULT
- Referential integrity
- Parameterized queries

**File:** `constraints.sql`

The examples demonstrate how database constraints can prevent invalid data and enforce relationships between tables.

Parameterized queries should be used by application code rather than constructing SQL statements through string concatenation.

---

## Database Normalization

Day 15 introduces database normalization and schema design.

Database normalization is the process of organizing database design to minimize redundancy and dependency anomalies while maintaining data integrity.

Topics include:

- Normalization forms (1NF, 2NF, 3NF, BCNF)
- Atomic values
- Repeating groups
- Partial dependencies
- Transitive dependencies
- Normalization benefits
- Trade-offs: normalization vs. denormalization
- Schema design best practices
- Foreign key relationships

**File:** `normalization.sql`

Normalization levels:

- **1NF (First Normal Form):** Remove repeating groups, ensure atomic values
- **2NF (Second Normal Form):** 1NF + No partial dependencies (depends only on primary key)
- **3NF (Third Normal Form):** 2NF + No transitive dependencies (no non-key fields depend on other non-key fields)
- **BCNF (Boyce-Codd Normal Form):** 3NF with additional constraints (every determinant is a candidate key)

The examples include normalized schema designs for e-commerce systems and queries on those normalized schemas.

---

## Pagination

Pagination
OFFSET pagination
Keyset/cursor pagination
Stable ordering

**File:** `pagination.sql`

---

### Day 18 — SQL Interview Patterns

Day 18 focuses on common interview query patterns:

- Top-N records
- Top-N per group
- Latest row
- Latest row per group
- Duplicate detection
- Duplicate rows

Important techniques include:

- ORDER BY + LIMIT
- ROW_NUMBER()
- PARTITION BY
- GROUP BY
- HAVING

---

## Day 22 — Django ORM Basics

Day 22 introduces Django's ORM as the application-facing layer for relational
database access.

Topics include:

- Django models
- Model fields
- QuerySets
- Filtering
- Creating records
- Updating records
- Deleting records
- QuerySet laziness
- ORM vs raw SQL trade-offs

File:

`django_orm_basics.md`

The ORM maps Python model operations to SQL while keeping database access
closely connected to application domain models.

---

# Repository Files

```text
databases/
├── README.md
├── aggregate_functions.sql
├── basics.sql
├── constraints.sql
├── ctes.sql
├── indexes.sql
├── joins.sql
├── normalization.sql
├── query_optimization.sql
├── subqueries.sql
├── transactions.sql
└── window_functions.sql
```

---

# Learning Progress

| Topic               | Status    |
| ------------------- | --------- |
| SQL Basics          | Completed |
| Joins               | Completed |
| Aggregate Functions | Completed |
| Subqueries          | Completed |
| Indexes             | Completed |
| Window Functions    | Completed |
| CTEs                | Completed |
| Query Optimization  | Completed |
| Transactions        | Completed |
| Constraints         | Completed |
| Normalization       | Completed |

---

# Learning Strategy

For each SQL topic:

1. Understand the underlying concept.
2. Study the syntax.
3. Write practical queries.
4. Understand query performance.
5. Understand data integrity and database constraints.
6. Practice interview-oriented problems.
7. Apply the concept to backend database operations.

The goal is to understand not only how to write SQL queries, but also how those queries behave in real backend applications.

---

## Day 23 — Django ORM Querying

Day 23 extends Django ORM fundamentals into related-object querying and
query-count awareness.

Topics include:

- Related-object querying
- `select_related()`
- `prefetch_related()`
- N+1 query patterns
- Query composition
- Choosing eager-loading strategies

File:

`django_orm_querying.md`

The goal is to make ORM code convenient without accidentally turning one API
request into a large number of database queries.

---

## Day 24 — ORM Performance

Day 24 focuses on performance issues that can be hidden behind ORM
abstractions.

Topics include:

- N+1 query detection
- `select_related()`
- `prefetch_related()`
- Query-count awareness
- Relationship loading trade-offs
- Inspecting generated SQL

Detailed notes:

`django_orm_querying.md`

## Day 25 — Django ORM Transactions

Day 25 applies transaction concepts through Django's ORM.

Topics include:

- `transaction.atomic()`
- Commit and rollback behavior
- Nested atomic blocks and savepoints
- `select_for_update()`
- Short transaction boundaries
- Concurrency and lock considerations

Detailed notes:

`django_orm_transactions.md`

The focus is on keeping related database writes consistent while avoiding
unnecessarily long transactions.

---

## Day 26 — Indexing in Django & Relational Databases

Day 26 connects relational-database indexing with Django model configuration.

Topics include:

- `db_index=True`
- Django `Meta.indexes`
- Composite indexes
- Index column order
- Query planner inspection with `EXPLAIN`
- Django `QuerySet.explain()`
- Read-performance vs write/storage trade-offs

Detailed notes:

`django_indexes.md`

---

## Day 27 — PostgreSQL JSON Fields

Day 27 introduces PostgreSQL-oriented features, with a focus on JSON and JSONB
for structured but flexible attributes.

Topics include:

- `JSONB`
- JSON field extraction
- JSON containment with `@>`
- JSON array membership
- `jsonb_set()` updates
- GIN indexing for JSONB
- Relational columns vs flexible JSON attributes

Detailed examples:

`postgresql_json_fields.sql`

JSONB should complement relational modeling rather than replace strongly typed
columns that require frequent joins, constraints, or conventional indexes.

---

## Day 28 — Advanced Pagination & Query Patterns

Day 28 extends pagination from the earlier API work into database-oriented
query design.

Topics include:

- Stable ordering
- Composite cursors
- Keyset/cursor pagination
- Filtering before pagination
- Count-query trade-offs
- Parameterized query values
- Allowlisting sort fields
- Indexing for common pagination patterns

Detailed examples:

`pagination.sql`

The goal is to keep pagination predictable and efficient as datasets grow,
while avoiding unsafe dynamic SQL construction.

---

## Day 29 — Database Migration Strategy & Backward-Compatible Schema Changes

Day 29 focuses on evolving relational schemas safely while multiple application
versions may coexist.

Topics include:

- Version-controlled migrations
- Expand-and-contract strategy
- Backward-compatible schema changes
- Safe column additions and removals
- Data backfills
- Constraint rollout
- Rolling-deployment compatibility

Detailed notes:

`migrations.md`

The goal is to make schema changes incrementally without breaking existing
application instances or consumers.

---

## Day 30 — SQL Review

Day 30 reviews the database concepts covered during Days 11–29.

Review areas:

- Transactions and atomicity
- Isolation and concurrency considerations
- Indexes and query-planner awareness
- Normalization and relational modeling
- Query optimization
- ORM vs raw SQL trade-offs
- Pagination and query patterns
- Migration-safe schema changes

The review connects individual SQL techniques to backend application behavior:
correctness, performance, maintainability, and safe schema evolution.

---

## Day 31 — Transaction Isolation Levels

Day 31 focuses on how transaction isolation affects concurrent database work.

Topics include:

- `READ UNCOMMITTED`
- `READ COMMITTED`
- `REPEATABLE READ`
- `SERIALIZABLE`
- Dirty reads
- Non-repeatable reads
- Phantom reads
- Stable transaction snapshots
- Isolation vs concurrency trade-offs

Detailed examples:

`isolation_levels.sql`

The examples are PostgreSQL-oriented. In PostgreSQL, `READ UNCOMMITTED`
behaves like `READ COMMITTED`, so dirty reads are not exposed.

---

## Day 32 — Deadlocks: Detection & Avoidance

Day 32 focuses on deadlocks that can occur when concurrent transactions hold
resources while waiting for resources held by each other.

Topics include:

- Deadlock cycles
- Consistent lock ordering
- Transaction scope
- PostgreSQL lock inspection
- Lock and statement timeouts
- Retry handling for safe operations

Detailed examples:

`deadlocks.sql`

The examples are PostgreSQL-oriented and include two-session deadlock
scenarios plus practical avoidance and observability queries.

---

## Day 33 — Query Plans, Joins & Index Usage

Day 33 applies query-plan reading to joins and index selection.

Topics include:

- `EXPLAIN`
- Estimated rows and cost
- Join strategies
- Index scans
- Composite indexes
- Join-column indexes
- Filtering before expensive operations
- Comparing plans rather than assuming an index is always beneficial

Detailed examples:

`query_optimization.sql`

The examples are PostgreSQL-oriented. Query plans should be measured with the
actual schema and data distribution because the optimizer may choose different
strategies as cardinality and statistics change.

---

## Day 34 — Database Partitioning

Day 34 introduces database partitioning as a way to divide a large logical
table into smaller physical partitions.

Topics include:

- Range partitioning
- List and hash partitioning concepts
- Partition pruning
- Partition-local indexes
- Default partitions
- Partition lifecycle management
- Partitioning vs sharding

Detailed examples:

`partitioning.sql`

The examples are PostgreSQL-oriented and use time-based range partitioning to
illustrate how date-filtered queries can avoid irrelevant partitions.

---

## Day 35 — Read Replicas & Replication Lag

Day 35 introduces read replicas as a way to scale read-heavy database
workloads while accounting for asynchronous replication lag.

Topics include:

- Primary and read-replica roles
- Read/write splitting
- Eventual consistency
- Read-after-write consistency
- Replication/replay lag
- Replica health and routing
- Fallback to the primary when consistency requirements demand it

Detailed examples:

`read_replicas.sql`

The examples are PostgreSQL-oriented and focus on the application-level
trade-off between read scalability and replica freshness.

---

## Day 36 — Full-Text Search

Day 36 introduces PostgreSQL full-text search for linguistic search over text
such as expense descriptions.

Topics include:

- `tsvector`
- `tsquery`
- `to_tsvector()`
- `plainto_tsquery()`
- `to_tsquery()`
- GIN indexes
- `ts_rank()`
- Search configuration and indexing trade-offs

Detailed examples:

`full_text_search.sql`

The examples use the existing Expense Tracker `category` and `description`
fields and demonstrate both search and relevance ranking.

---

## Day 37 — Database Observability & Slow Query Logs

Day 37 introduces PostgreSQL observability techniques for identifying slow,
frequent, and resource-heavy queries.

Topics include:

- `pg_stat_statements`
- Total execution time
- Mean execution time
- Rows per call
- Slow-query logging configuration
- Observation windows and statistics reset
- Correlating database activity with application logs

Detailed examples:

`observability.sql`

The examples are PostgreSQL-oriented and focus on measuring query behavior
before making optimization decisions.

---

## Day 38 — Concurrent Writes & Data Integrity

Day 38 focuses on protecting database invariants when multiple transactions
write concurrently.

Topics include:

- Unique constraints and idempotency keys
- Row-level locking with `FOR UPDATE`
- Atomic conditional updates
- Optimistic concurrency with version columns
- Serializable transactions
- Handling serialization and constraint failures

Detailed examples:

`concurrent_writes.sql`

The examples are PostgreSQL-oriented and emphasize keeping transactions short
and making concurrency conflicts explicit rather than silently overwriting
state.

---

## Day 39 — Database Design Review

Day 39 reviews database design decisions using the Expense Tracker schema as a
reference workload.

Topics include:

- Primary keys
- `NOT NULL`, `CHECK`, and uniqueness constraints
- Index selection
- Composite index column order
- Query-plan inspection with `EXPLAIN (ANALYZE, BUFFERS)`
- Transaction boundaries
- Backward-compatible schema evolution

Detailed examples:

`database_design_review.sql`

The examples emphasize designing around measured access patterns and explicit
data invariants rather than adding indexes or constraints indiscriminately.

---

## Day 40 — Monthly Review + Timed Assessment

Day 40 reviews the database concepts developed during the Databases &
Distributed Systems phase.

Review areas:

- Transactions and isolation levels
- Concurrent writes and deadlocks
- Indexes and query optimization
- Normalization and schema design
- CTEs, joins, subqueries, and window functions
- Partitioning and replication
- Connection pooling and read replicas
- PostgreSQL JSON and full-text search considerations
- Database observability and production integrity

The assessment connects query correctness, performance, concurrency, and
operational database decisions to backend application behavior.

---

## Day 41 — Database Containers & Initialization

Day 41 introduces database containers as an isolated runtime for local
development and repeatable database bootstrapping.

Topics include:

- PostgreSQL containers
- Initialization scripts
- Schema creation during first database initialization
- Seed data
- Idempotent bootstrap statements
- Keeping database state outside the application image

File:

`database_container_init.sql`

The initialization script is designed to be placed in PostgreSQL's
`/docker-entrypoint-initdb.d/` directory when creating a fresh database
container.

---

## Day 42 — Database Migrations in Containers

Day 42 introduces the relationship between database initialization,
migration steps, and container startup.

Topics include:

- Baseline schema initialization
- Idempotent migration statements
- Migration version tracking
- PostgreSQL initialization mounts
- Ordering initialization and migration scripts
- Persistent database volumes
- Production migration-tool considerations

File:

`container_migrations.sql`

The example records a migration version in `schema_migrations` and adds an
Expense Tracker category index. The migration is intentionally idempotent for
local container practice.

---

## Day 43 — Production Engineering

Day 43 introduces production-oriented schema migration practices.

Topics include:

- Migration version tracking
- Idempotent additive changes
- Transactional migration boundaries
- Expand-and-contract thinking
- Migration testing and operational safety

File:

`production_migrations.sql`

---

## Day 44 — Backup & Restore

Day 44 introduces production database recovery concepts.

Topics include:

- Logical vs physical backups
- Full and incremental backup concepts
- Point-in-time recovery
- Recovery Point Objective (RPO)
- Recovery Time Objective (RTO)
- Restore testing and backup validation
- Backup security and retention

File:

`backup_restore.sql`

---

## Day 45 — Connection Pooling & Production DB Settings

Day 45 connects database connection pooling with production database capacity
and operational settings.

Topics include:

- PostgreSQL connection limits
- Active connection monitoring
- Bounded application-side pools
- Reserving connection capacity
- Connection and statement timeouts
- Keeping database credentials outside source control

File:

`production_connection_pooling.sql`

---

## Day 46 — Query Monitoring

Day 46 focuses on identifying expensive and high-frequency SQL workloads in
production.

Topics include:

- `pg_stat_statements`
- Total execution time
- Mean query latency
- Query frequency
- Rows returned per call
- Slow-query and lock-wait logging controls
- Resetting statement statistics only after an observation window

File:

`query_monitoring.sql`

---

## Day 47 — Least-Privilege Database Access

Day 47 applies the principle of least privilege to database access.

Topics include:

- Separate runtime and read-only database roles
- Schema-level permissions
- Table-level `SELECT`, `INSERT`, `UPDATE`, and `DELETE` grants
- Sequence permissions required by inserts
- Default privileges for future objects
- Avoiding administrative capabilities for application runtime roles
- Reviewing effective grants during deployment

File:

`least_privilege.sql`

Database passwords in the example are placeholders and should be supplied by a
secret-management mechanism rather than committed credentials.

---

## Day 48 — Secure Query Patterns & Parameterization

Day 48 focuses on preventing SQL injection and keeping query construction
safe.

Topics include:

- Bound parameters
- Parameterized `WHERE` clauses
- Safe pagination parameters
- Parameterized pattern matching
- Allow-list validation for dynamic identifiers
- Keeping authorization constraints separate from injection protection

File:

`secure_query_patterns.sql`

The examples use PostgreSQL-style positional parameters such as `$1` and `$2`.

---

## Day 49 — Production Troubleshooting

Day 49 focuses on read-only SQL diagnostics used during production incidents.

Topics include:

- Active-session inspection
- Long-running query identification
- `pg_stat_statements` analysis
- Wait-event inspection
- Lock blocker identification
- Long-running transaction detection

File:

`production_troubleshooting.sql`

The examples are PostgreSQL-oriented and are intended for an appropriately
restricted operational role.

---

## Day 50 — Review + Weak-Area Repair

Day 50 consolidates the SQL and database concepts covered during Production
Engineering and the preceding distributed-systems phase.

Review areas:

- Transactions and isolation
- Concurrent writes and deadlocks
- Indexes and query optimization
- Connection pooling
- Production migrations
- Backup and restore concepts
- Query monitoring and troubleshooting
- Least privilege and secure query patterns
- Production database configuration and integrity

The session focuses on repairing weak areas and connecting SQL correctness,
performance, security, and operational troubleshooting to backend behavior.

---

## Day 51 — RAG Metadata / Query Patterns

Day 51 introduces relational query patterns for RAG metadata.

Topics include:

- Tenant-aware document metadata
- Document and chunk modeling
- PostgreSQL JSONB metadata
- GIN indexing for metadata filters
- Parameterized retrieval filters
- Source-level ingestion quality checks

File:

`rag_metadata_query_patterns.sql`

The examples focus on filtering and organizing retrieval candidates before a
vector-similarity or reranking stage.

---

## Day 52 — Vector Search Data Modeling

Day 52 introduces relational modeling for vector-search workloads.

Topics include:

- Documents and document chunks
- Tenant-aware metadata
- Embedding vectors
- JSONB metadata filters
- `pgvector` similarity search
- HNSW indexing
- Parameterized tenant-aware retrieval

File:

`vector_search_data_modeling.sql`

The schema keeps structured document metadata in PostgreSQL while adding a
vector representation for semantic retrieval.

---

## Day 53 — Metadata Filtering for Retrieval

Day 53 focuses on filtering retrieval candidates before ranking.

Topics include:

- Tenant-aware filtering
- Document-type and language filters
- JSONB metadata containment
- Nested JSONB attribute filtering
- Candidate filtering before vector similarity
- Parameterized retrieval queries

File:

`retrieval_metadata_filtering.sql`

The examples keep authorization and tenant boundaries in the retrieval query
while leaving vector ranking to a later stage.

---

## Day 54 — Evaluation Dataset Storage

Day 54 introduces relational storage for reproducible RAG evaluation datasets
and evaluation runs.

Topics include:

- Evaluation cases and dataset versions
- Expected answers and relevant source chunks
- Evaluation run and pipeline version tracking
- Retrieval and answer-quality metrics
- Latency and token-usage measurements
- Indexes for repeatable test-set selection and result lookup

File:

`evaluation_dataset_storage.sql`

The schema separates stable test cases from individual evaluation runs so the
same dataset can be compared across retrieval, prompt, model, or pipeline
versions.

---

## Day 55 — Agent / Tool Execution Logs

Day 55 adds database structures for observing and auditing agent runs and tool
execution.

Topics include:

- Agent runs
- Tool-call requests
- Tool-call status
- Tool results
- Error codes
- Session-level lookup
- Tool execution indexes

File:

`agent_tool_execution_logs.sql`

---

## Day 56 — Conversation / Session Persistence

Day 56 adds relational persistence patterns for AI conversations and agent
sessions.

Topics include:

- Agent session records
- Ordered conversation messages
- Context snapshots
- Session status and lifecycle
- JSONB metadata
- Tenant-aware indexes
- Context-version tracking

File:

`conversation_session_persistence.sql`

The schema separates durable conversation history from summarized context so
the application can reconstruct recent messages while retaining versioned
context snapshots.

---

## Day 57 — Tool / Resource Metadata Modeling

Day 57 models metadata for MCP-style servers, tools, and resources.

Topics include:

- MCP server registration
- Tool names and descriptions
- JSON input schemas
- Resource URIs
- Resource metadata
- Tenant-aware discovery
- Enabled/disabled capability states
- Discovery indexes

File:

`tool_resource_metadata_modeling.sql`

The schema keeps capability metadata separate from execution data so discovery,
authorization, and operational state can evolve independently.

---

## Day 58 — Evaluation Result Storage

Day 58 models persistent storage for AI evaluation runs and per-case results.

Topics include:

- Evaluation datasets and versions
- Evaluation cases
- Pipeline/model/prompt version tracking
- Per-case evaluation results
- Retrieval and answer scores
- Latency and token usage
- Pass/fail outcomes
- Run-level comparison queries

File:

`evaluation_result_storage.sql`

The schema separates reusable evaluation datasets from individual runs so
pipeline changes can be compared without changing the underlying test cases.

---

## Day 59 — Usage / Cost Analytics

Day 59 adds relational usage-event storage for AI API cost and performance
analytics.

Topics include:

- Tenant and request identifiers
- Provider and model tracking
- Input/output token counts
- Latency measurement
- Estimated request cost
- Cache-hit tracking
- Rate-limit and provider failure outcomes
- Daily model-level and tenant-level cost queries
- Endpoint latency and failure summaries

File:

`usage_cost_analytics.sql`

The schema makes token usage, latency, cost, and operational outcomes queryable
without coupling analytics to a specific AI provider.

---

## Day 60 — SQL Review

Day 60 consolidates the SQL and database concepts covered through the GenAI
Engineering phase.

Review areas:

- Joins, grouping, subqueries, and CTEs
- Window functions and analytical queries
- Transactions and isolation
- Concurrent writes and deadlocks
- Indexes and query optimization
- Connection pooling and production migrations
- JSON/metadata modeling for AI workloads
- Usage, cost, evaluation, and retrieval analytics
- Secure query patterns and least privilege

No new SQL implementation is required. Existing schemas and queries are reused
for timed review, correctness checks, and weak-area repair.

---

## Day 61 — Schema Design

Day 61 applies LLD thinking to relational data modeling for the Task Manager.

Topics include:

- Entity and relationship boundaries
- Primary and foreign keys
- Referential integrity
- Status and priority constraints
- Task dependency modeling
- Composite and partial indexes
- Query patterns that match expected access paths

File:

`schema_design.sql`

The schema keeps users, projects, tasks, and task dependencies explicit while
using constraints and indexes to enforce important invariants at the database
boundary.

---

## Day 62 — Relational Modeling Exercise

Day 62 applies LLD thinking to relational data modeling for the Expense Tracker.

Topics include:

- Explicit entity boundaries
- Normalized category and tag relationships
- Many-to-many relationship modeling
- Monetary precision with `NUMERIC`
- Foreign-key and uniqueness constraints
- Composite indexes aligned with common access paths
- Aggregation queries across related entities

File:

`relational_modeling.sql`

The exercise models expenses, categories, tags, and tag links without replacing
the existing Expense Tracker schema or earlier database work.

---

## Day 63 — Schema Trade-offs

Day 63 evaluates relational schema choices for a notification service.

Topics include:

- Normalized notification and template entities
- Separate delivery state for channel-specific processing
- Foreign-key and uniqueness constraints
- Queue-oriented partial indexes
- Recipient and status access paths
- Join cost versus denormalized read state
- Synchronization complexity introduced by denormalization

File:

`schema_tradeoffs.sql`

The exercise compares normalized ownership and delivery-state boundaries with the
potential read-performance benefit and consistency cost of denormalized status.

---

## Day 64 — Database-per-Service Schema

Day 64 applies service ownership principles to relational schema design.

Topics include:

- Service-owned schemas
- URL Service and Identity Service boundaries
- Local indexes aligned with service-owned access paths
- External identifiers without cross-service foreign keys
- Avoiding cross-service database joins
- Eventual-consistency and projection considerations
- Distributed workflow trade-offs

File:

`database_per_service_schema.sql`

The exercise intentionally keeps the URL and identity data boundaries separate.
Cross-service relationships are represented through application-level
identifiers rather than database-level foreign keys.

---

## Day 65 — Scaling Relational Databases

Day 65 focuses on scaling relational databases from measured workload
characteristics rather than immediately introducing distributed complexity.

Topics include:

- Query and index optimization as the first scaling step
- Connection and concurrency saturation
- Read replicas and replica lag
- Partitioning large append-heavy tables
- Cache/database interaction
- Operational metrics for database capacity
- A measured progression toward sharding

File:

`scaling_relational_databases.sql`

The exercise uses URL Shortener event data to demonstrate access-path indexes,
time partitioning, read-replica considerations, and a practical scaling
sequence.

---

## Day 66 — Caching and Database Interaction

Day 66 connects database behavior with application-level caching.

Topics include:

- Cache-aside reads
- Database fallback on cache misses
- Post-commit cache invalidation
- TTLs as a bounded staleness safeguard
- Negative caching and cache stampedes
- Replica-read and read-after-write considerations
- Cache-key completeness for filtered and paginated queries

File:

`caching_database_interaction.sql`

The SQL remains PostgreSQL-oriented while the Redis/cache behavior is documented
as application-level pseudocode and design guidance.

---

## Day 67 — Queue / Event Persistence

Day 67 models durable event and notification-delivery state for queue-oriented
backend workflows.

Topics include:

- Transactional outbox state
- Pending-event indexes
- Channel-specific delivery state
- Idempotent delivery constraints
- Retry scheduling
- `FOR UPDATE SKIP LOCKED` worker claiming
- At-least-once processing trade-offs

File:

`queue_event_persistence.sql`

The examples are PostgreSQL-oriented. The message broker remains outside the
database, while the database provides durable intent and delivery state.

---

## Day 68 — Chat / Message Schema

Day 68 models the relational state needed by a chat application.

Topics include:

- Users, rooms, and room membership
- Durable message identity
- Client idempotency keys
- Read cursors
- Deterministic cursor-based history pagination
- Access-path indexes for room history and membership
- Unread-message counting
- Retention and archival considerations

File:

`chat_message_schema.sql`

The exercise is PostgreSQL-oriented and keeps live WebSocket state outside the
relational schema while treating PostgreSQL as the durable source of message
history.

---

## Day 69 — Feed / Query Design

Day 69 applies relational query design to a read-heavy News Feed workload.

Topics include:

- Follow relationships and author timelines
- Fan-out-on-read queries
- Cursor pagination with stable ordering
- Materialized user-feed entries
- Indexes for following, author timelines, and feed reads
- Hybrid fan-out strategies
- `EXPLAIN (ANALYZE, BUFFERS)` as the validation step
- Caching and feed freshness as application-level concerns

File:

`feed_query_design.sql`

The SQL is PostgreSQL-oriented and deliberately keeps fan-out policy and cache
behavior outside the relational schema.

---

## Day 71 — SQL Interview Set 1

Day 71 practices common SQL interview patterns: filtering and ordering, LEFT
JOINs, aggregation with HAVING, correlated subqueries, and counting related
records while preserving empty categories.

File: `interview_set_1.sql`.

The exercises use illustrative table names and PostgreSQL-compatible syntax;
adapt names and schema details to the interview prompt.

---

## Day 72 — SQL Interview Set 2: Joins and Grouping

Day 72 focuses on joining related tables and aggregating the result correctly.

File: `interview_set_2.sql`.

The practice set covers INNER and LEFT JOINs, join conditions, counting related
rows without losing empty parent groups, `GROUP BY`, `HAVING`, conditional
aggregation, and duplicate-row pitfalls. The queries use illustrative table
names and PostgreSQL-compatible syntax; adapt them to the schema in an
interview prompt.

---

## Day 74 — Indexes and Query Optimization Interview Review

`interview_set_4.sql` provides PostgreSQL-oriented practice for composite and partial indexes, range predicates, query plans, aggregation, and index trade-offs.

Review execution plans and workload characteristics before recommending an index. `EXPLAIN ANALYZE` executes the statement, so use it carefully with statements that mutate data.

---

## Day 75 — Transactions and Isolation Interview Review

Added `transactions_isolation_interview.md` covering ACID, isolation levels, concurrency anomalies, locking, deadlocks, and transaction-focused interview scenarios.
---

## Day 76 — Timed SQL Interview Set

Added `interview_set_5.sql` with eight PostgreSQL-oriented timed exercises covering aggregation, anti-joins, window functions, latest-row selection, date grouping, `HAVING`, data-quality checks, and index-design discussion. Confirm table and column names against the target schema before execution.

---

## Day 78 — Mixed SQL Interview Set

Added `interview_set_6.sql` with PostgreSQL practice for outer joins, aggregates,
CTEs, window functions, anti-joins, date grouping, index trade-offs, and
concurrent state changes. Confirm table and column names against the target
schema before execution.

---

## Day 79 — Mixed Timed Assessment

File: `mixed_timed_assessment.sql`

A PostgreSQL practice set covering outer joins, aggregation, window functions, CTEs, `HAVING`, and query-plan/index evaluation. Review the schema assumptions and inspect actual query plans before applying index changes in a real database.

---

## Day 81 — Full SQL Interview Set

File: `full_interview_set.sql`

PostgreSQL practice covering outer joins, revenue aggregation, ranking, monthly comparisons with `LAG`, `HAVING`, and evidence-based index evaluation. Verify the assumed schema before running queries.

---

## Day 82 — Transactions and Optimization Review

File: `transactions_optimization_review.sql`

PostgreSQL-oriented review of row locking, conditional updates, idempotency
records, transaction boundaries, and evidence-based index evaluation. The schema
is illustrative; adapt parameters and table names, and inspect query plans before
applying tuning changes.

---

## Day 83 — Indexing and Schema Review

`day83_indexing_schema_review.sql` reviews composite and partial indexes,
database-enforced constraints, index inventory, and query-plan inspection.

Review indexes against real query predicates and ordering, then verify plans
with representative data. Indexes improve selected reads but add storage and
write overhead; avoid adding them without an access-pattern rationale.

---

## Day 84 — Production Database Review

`day84_production_database_review.sql` contains PostgreSQL examples for session and table-size inspection, conditional updates, constraint/index review, least privilege, migration safety, and backup/restore readiness. Verify object names and run statements only in an appropriate environment.

---

## Day 86 — Security and Integrity Review

File: `day86_security_integrity_review.sql`

Contains PostgreSQL examples for privilege auditing, least-privilege grants, integrity checks, parameterized queries, and row-level security inventory. Review object names and existing data before applying any migration or privilege change.
