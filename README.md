# Backend Engineer Roadmap

![CI](https://github.com/Prithu-Nagar/backend-engineer-roadmap/actions/workflows/ci.yml/badge.svg)

A structured roadmap to become a Backend Engineer through consistent
learning, hands-on coding, and project-based development.

This repository documents my journey towards becoming an interview-ready
Backend Engineer. It combines Data Structures & Algorithms, Python,
Backend Development, SQL, System Design, Generative AI, and practical
projects into a single organized learning repository.

The primary objective is not just to study these topics, but to
implement them with clean, well-documented code while maintaining a
repository that demonstrates continuous learning and practical
problem-solving.

## Getting started

This repository is a learning and portfolio monorepo, not a single application.
There is no root-wide virtual environment or dependency installation to run.
Each Phase 2 project owns its dependency manifest, configuration, database
lifecycle, startup command, tests, and demonstration instructions.

```bash
git clone https://github.com/Prithu-Nagar/backend-engineer-roadmap.git
cd backend-engineer-roadmap
```

To run a project, open its entry in the [project index](projects/README.md),
change into that project's directory, and follow only its README. Do not reuse
another project's virtual environment or local database. The Phase 1 learning
materials are organized under `dsa/`, `leetcode/`, `python/`, `backend/`,
`sql/`, `system-design/`, and `genai/`.

---

## Repository Goals

- Strengthen problem-solving using Data Structures & Algorithms.
- Master Python for backend development.
- Learn backend development with Flask, Django/DRF, and FastAPI.
- Build strong SQL fundamentals.
- Understand core System Design concepts.
- Explore Generative AI fundamentals.
- Develop a production-style backend project incrementally.

---

# Roadmap

## Data Structures & Algorithms

- ✅ Arrays
- ✅ Strings
- ✅ Linked List
- ✅ Stack
- ✅ Queue
- ✅ Binary Search
- ✅ Binary Trees
- ✅ Binary Search Trees
- ✅ Heap
- ✅ Graph
- ✅ Shortest Path / Dijkstra
- ✅ Dynamic Programming
- ✅ 1D DP
- ✅ 2D DP
- ✅ Intervals
- ✅ Greedy Algorithms
- ✅ Prefix Sums / Difference Arrays

---

## Python

- ✅ Iterables & Iterators
- ✅ `enumerate()`
- ✅ `zip()`
- ✅ List Comprehensions
- ✅ Dictionary Comprehensions
- ✅ Functions
- ✅ `*args` & `**kwargs`
- ✅ Variable Scope (LEGB)
- ✅ Lambda Functions
- ✅ First-Class Functions
- ✅ Higher-Order Functions
- ✅ Nested Functions
- ✅ Closures
- ✅ Decorators
- ✅ Generators
- ✅ Exception Handling
- ✅ Context Managers
- ✅ Threading
- ✅ Multiprocessing
- ✅ AsyncIO
- ✅ Type Hints
- ✅ Dataclasses
- ✅ OOP Design
- ✅ Composition vs Inheritance
- ✅ SOLID Principles
- ✅ Packaging & Virtual Environments
- ✅ Dependency Management
- ✅ FastAPI Typing & Pydantic Models
- ✅ Async Testing & Mocks

---

## Backend

- ✅ HTTP Fundamentals
- ✅ Flask Basics
- ✅ Flask Routing
- ✅ REST APIs
- ✅ Flask Blueprints
- ✅ Request & Response Handling
- ✅ Error Handling
- ✅ Authentication Fundamentals
- ✅ Authorization
- ✅ JWT
- ✅ Logging
- ✅ Testing
- ✅ API Documentation
- ✅ OpenAPI / Swagger
- ✅ Django
- ✅ Django REST Framework
- ✅ FastAPI
- ✅ FastAPI API Testing
- ✅ Job Scheduling
- ✅ Docker
- ✅ Docker Compose (learning and deployment exercises)
- ✅ Deployment concepts and deployment-readiness exercises

---

## SQL

- ✅ SQL Basics
- ✅ Joins
- ✅ Aggregate Functions
- ✅ Subqueries
- ✅ Common Table Expressions (CTEs)
- ✅ Window Functions
- ✅ Indexes
- ✅ Query Optimization
- ✅ Django/relational database indexing
- ✅ Transactions
- ✅ Constraints
- ✅ Database Normalization
- ✅ PostgreSQL JSON / JSONB
- ✅ Database Migration Strategy
- ✅ Database Partitioning

---

## System Design

- ✅ Monolith vs Microservices
- ✅ Reverse Proxy
- ✅ Load Balancing
- ✅ Caching
- ✅ Database Scaling
- ✅ Redis
- ✅ Authentication & Authorization
- ✅ API Gateway
- ✅ Rate Limiting
- ✅ Idempotency
- ✅ Idempotency Keys
- ✅ Duplicate Request Handling
- ✅ Service Communication
- ✅ Message Queue Semantics
- ✅ Event-Driven Architecture
- ✅ Schema Evolution & Backward Compatibility
- ✅ Database Partitioning / Sharding
- ✅ Kafka concepts and event-driven design (no live broker deployment claimed)

---

## Generative AI

- ✅ Prompt Engineering
- ✅ Prompt Chaining
- ✅ Prompt Templates
- ✅ Tokens & Tokenization
- ✅ Embeddings
- ✅ Vector Databases
- ✅ Retrieval-Augmented Generation (RAG)
- ✅ RAG Evaluation
- ✅ Tool Integration
- ✅ LangChain
- ✅ AI Agents
- ✅ LangChain + FastAPI Integration
- ✅ Model Context Protocol fundamentals and client/server flow

---

## Projects

The repository contains eight scoped backend portfolio projects. The current
implementation status and honest MVP boundaries are tracked in
[`projects/README.md`](projects/README.md) and the
[portfolio release audit](projects/PORTFOLIO_RELEASE.md).

| Project | Implementation | Status |
|---|---|---|
| [Task Manager REST API](projects/task-manager/README.md) | Flask API with JWT authentication, owner-scoped CRUD, validation, filtering, sorting, pagination, project-local migrations and tests | MVP verified — acceptance complete (v1.0-portfolio); live PostgreSQL checked |
| [URL Shortener](projects/url-shortener/README.md) | Django/DRF URL creation and redirect lifecycle, persistence, click analytics, scoped throttling, migrations and tests; FastAPI comparison is separate | MVP verified — acceptance complete (v1.0-portfolio); live Redis cache checked |
| [Expense Tracker](projects/expense-tracker/README.md) | Standalone FastAPI CRUD/reporting API, project-owned SQLite bootstrap, configured bearer-token owner scope, isolated tests and worker demo | MVP verified — acceptance complete (v1.0-portfolio); live PostgreSQL checked |
| [RAG / Agent Prototype](projects/rag-agent-prototype/README.md) | Offline ingestion/retrieval, grounded-generation and abstention tests, bounded tools and retrieval evaluation | Offline MVP verified — live OpenAI path is a documented opt-in (`OPENAI_API_KEY`), not part of acceptance |
| [Rate Limiter](projects/rate-limiter/README.md) | In-process token bucket, Redis Lua adapter, Flask middleware and deterministic adapter tests | MVP verified — acceptance complete (v1.0-portfolio); live Redis concurrency checked |
| [Notification System](projects/notification-service/README.md) | Flask API/worker workflow, local provider, retries, delivery status and idempotency | MVP verified — queue/state/provider intentionally in-memory (durable broker out of scope) |
| [Chat Application](projects/chat-application/README.md) | Authenticated rooms, SQLite history, WebSocket messaging and reconnect-safe IDs | MVP verified — acceptance complete (single-process socket registry, intentional) |
| [News Feed](projects/news-feed/README.md) | Authenticated users/follows/posts, SQLite persistence and cursor-paginated feed | MVP verified — acceptance complete (v1.0-portfolio) |

See the [project index](projects/README.md), [portfolio architecture map](projects/PORTFOLIO_RELEASE.md#architecture-and-demo-map), and [resume pack](projects/RESUME_PACK.md). “MVP verified” describes the acceptance decision recorded in the release audit, not a claim of production hardening. The [portfolio release audit](projects/PORTFOLIO_RELEASE.md) — final decision dated 2026-12-07, **READY**, tagged `v1.0-portfolio` — records the evidence: clean-clone CI on Python 3.12 and 3.14, 236 project tests, live Redis and live PostgreSQL checks, with each project's honest limitation noted above. The [Day 7 audit section](projects/PORTFOLIO_RELEASE.md#day-7-final-acceptance) is kept as the historical record of what was still pending at that time; it is superseded by the 2026-12-07 decision.

---

# Progress

## ✅ Day 1

### DSA

- Arrays

### Python

- Iterables & Iterators
- `enumerate()`
- `zip()`
- List Comprehensions
- Dictionary Comprehensions

### SQL

- SQL Basics

### LeetCode

- Two Sum
- Contains Duplicate
- Valid Anagram

---

## ✅ Day 2

### DSA

- Strings

### Python

- Functions
- `*args` & `**kwargs`
- Variable Scope (LEGB)
- Lambda Functions

### Backend

- HTTP Fundamentals

### SQL

- Joins

### LeetCode

- Valid Palindrome
- Reverse String
- Is Subsequence

---

## ✅ Day 3

### DSA

- Linked List

### Python

- First-Class Functions
- Higher-Order Functions
- Nested Functions
- Closures

### SQL

- Aggregate Functions

### LeetCode

- Reverse Linked List
- Merge Two Sorted Lists
- Linked List Cycle

---

## ✅ Day 4

### DSA

- Stack

### Python

- Decorators

### Backend

- Flask Basics
- Flask Routing
- REST APIs

### SQL

- Subqueries

### System Design

- Monolith vs Microservices

### Generative AI

- Prompt Chaining

### Projects

- Task Manager REST API Setup

### LeetCode

- Valid Parentheses
- Min Stack
- Baseball Game

---

## ✅ Day 5

### DSA

- Queue

### Python

- Generators

### Backend

- Flask Routing

### SQL

- Common Table Expressions (CTEs)

### System Design

- Reverse Proxy

### Generative AI

- Prompt Templates
- Tokens & Tokenization

### Projects

- Task Manager REST API Routing

### LeetCode

- Implement Queue using Stacks
- Number of Recent Calls
- Time Needed to Buy Tickets

---

## ✅ Day 6

### DSA

- Binary Search

### Python

- Exception Handling

### Backend

- REST APIs
- CRUD operations

### SQL

- Window Functions

### System Design

- Load Balancer

### Generative AI

- Embeddings

### Projects

- Task Manager CRUD API

### LeetCode

- Binary Search
- Search Insert Position
- Guess Number Higher or Lower

---

## ✅ Day 7

### DSA

- Binary Trees

### Python

- Context Managers

### Backend

- Flask Blueprints

### SQL

- Indexes

### System Design

- Caching

### Generative AI

- Vector Databases

### Projects

- Task Manager REST API Architecture

### LeetCode

- Maximum Depth of Binary Tree
- Invert Binary Tree
- Same Tree

---

## ✅ Day 8

### DSA

- Binary Search Trees

### Python

- Threading

### Backend

- Flask Request & Response Handling

### SQL

- Query Optimization

### System Design

- Database Scaling

### Generative AI

- Retrieval-Augmented Generation (RAG)

### Projects

- Task Manager API Request & Response Handling

### LeetCode

- Search in a Binary Search Tree
- Validate Binary Search Tree
- Minimum Distance Between BST Nodes

---

## ✅ Day 9

### DSA

- Heap

### Python

- Multiprocessing

### Backend

- Error Handling

### SQL

- Transactions

### System Design

- Redis

### Generative AI

- RAG Evaluation

### LeetCode

- Kth Largest Element in an Array
- Top K Frequent Elements
- Last Stone Weight

---

## ✅ Day 10

### DSA

- Graphs

### Backend

- Authentication Fundamentals

### SQL

- Constraints

### System Design

- Authentication & Authorization

### Generative AI

- Tool Integration

### Projects

- Task Manager Authentication & Authorization Architecture

### LeetCode

- Number of Islands
- Clone Graph
- Course Schedule

---

## ✅ Day 11

### DSA

- Dynamic Programming
- 1D DP
- 2D DP
- DP State
- Recurrence
- Memoization vs Tabulation
- Space Optimization

### Python

- AsyncIO Fundamentals
- Event Loop
- Coroutines
- async / await

### Backend

- JWT Authentication
- Access Tokens
- Token Validation

### SQL

- Transactions
- ACID
- Isolation Levels
- Locks

### System Design

- API Gateway Fundamentals

### Projects

- Task Manager JWT Authentication

### LeetCode

- Climbing Stairs
- House Robber
- Min Cost Climbing Stairs

---

## ✅ Day 12

### DSA

- Dynamic Programming --- 2D DP
- Grid / State Formulation

### Python

- AsyncIO Tasks
- `asyncio.gather()`
- Timeouts
- Cancellation

### SQL

- Constraints
- PRIMARY KEY
- FOREIGN KEY
- UNIQUE
- CHECK
- NOT NULL

### Backend

- Authorization
- Roles
- Permissions
- Role-Based Access Control (RBAC)

### System Design

- Rate Limiting

### Projects

- Task Manager Authorization
- Role-Based Access Control (RBAC)

### LeetCode

- Unique Paths
- Minimum Path Sum
- Longest Common Subsequence

---

## ✅ Day 13

### DSA

- Graph BFS/DFS Patterns
- Multi-source BFS
- Grid Traversal

### Python

- AsyncIO vs Threading vs Multiprocessing
- Choosing the right concurrency model

### Backend

- Logging Fundamentals
- Log Levels
- Logger
- Handlers
- Formatters
- Exception Logging
- Structured Logging

### SQL

- EXPLAIN
- Query Plans
- Selectivity
- Index Usage
- Query Performance

### System Design

- Fixed Window
- Sliding Window
- Token Bucket
- Rate Limiting

### Generative AI

- LangChain Fundamentals
- Models
- Prompts
- Prompt Templates
- Chains
- Basic Composition

### LeetCode

- Flood Fill
- Rotting Oranges
- Binary Tree Level Order Traversal

---

## ✅ Day 14

### DSA

- Shortest-path graph patterns
- Dijkstra-style shortest path
- BFS on grid-based shortest paths

### Python

- Type Hints
- Function annotations
- `Optional` and built-in generic types
- Improving code readability and editor support

### Backend

- Testing Basics
- Unit tests
- Assertions
- Python test structure
- Task Manager logging and validation checks

### Projects

- Task Manager logging configuration
- Basic automated tests for authorization rules

### LeetCode

- Network Delay Time
- Shortest Path in a Binary Matrix

### SQL

- Index Design
- Composite Indexes
- Covering Indexes
- Index Usage and Query Plans

### System Design

- API Gateway
- Rate Limiting
- API Gateway + Rate Limiting Architecture

---

## ✅ Day 15

### DSA

- Heap Advanced Patterns
- K Closest Points to Origin
- Merge K Sorted Lists
- Find Median from Data Stream

### Python

- Dataclasses
- Automatic `__init__`, `__repr__`, `__eq__` generation
- Field defaults and `field(default_factory=...)`
- Post-initialization with `__post_init__`
- Immutable dataclasses with `frozen=True`

### Backend

- Flask Testing
- pytest-flask integration
- Test client for simulating HTTP requests
- Fixtures for Flask applications
- Testing request/response cycles
- Mock testing patterns

### SQL

- Database Normalization
- 1NF, 2NF, 3NF normalization forms
- Atomic values and repeating groups
- Partial and transitive dependencies
- Schema design best practices

### Projects

- Task Manager Testing
- Pytest fixtures and configuration
- Testing authentication and authorization
- Testing task CRUD operations
- Permission and access control tests

### LeetCode

- K Closest Points to Origin
- Merge K Sorted Lists
- Find Median from Data Stream

---

## ✅ Day 16

### DSA

- Hashing
- Frequency Maps
- Sets
- Hash Collision Intuition

### Python

- Python Memory Model
- Object References
- Mutability
- Identity vs Equality
- Shallow Copy
- Deep Copy

### SQL

- Views
- Materialized View Concept
- When to Use Views
- Views vs Materialized Views

### LeetCode

- Group Anagrams
- Longest Consecutive Sequence
- Subarray Sum Equals K

### Backend

- API Validation
- Schemas
- Input Sanitization

### System Design

- Redis Data Structures
- Caching Patterns

### Generative AI

- LangChain Retrievers
- Prompt Pipelines

### Projects

- Task Manager API Validation
- Request Schemas
- Input Sanitization

---

## ✅ Day 17

### DSA

- Sliding Window
- Fixed-size and variable-size windows
- Two-pointer window movement

### Python

- Advanced iterator patterns
- Advanced generator patterns
- Lazy evaluation
- Generator pipelines

### SQL

- Pagination
- OFFSET pagination
- Keyset/cursor pagination
- Stable ordering

### LeetCode

- Longest Substring Without Repeating Characters
- Minimum Size Subarray Sum
- Permutation in String

### Backend

- Pagination
- Filtering
- Sorting
- API query parameters

### System Design

- Pagination at scale
- OFFSET vs keyset/cursor pagination

### Projects

- Task Manager pagination
- Task filtering
- Task sorting
- Pagination metadata

---

# Repository Structure

``` text
backend/
dsa/
genai/
leetcode/
projects/
python/
sql/
system-design/
```

---

## ✅ Day 18

### DSA

- Two Pointers

### Python

- Context Managers
- Decorators

### SQL

- Top-N
- Latest Row
- Duplicate Detection
- Top-N per Group
- Latest Row per Group

### LeetCode

- Two Sum II
- 3Sum
- Container With Most Water

### Backend

- Error Response Standards
- HTTP Status Codes
- Consistent API Errors

### System Design

- Resilience
- Retries
- Timeouts
- Exponential Backoff
- Idempotency

### Projects

- Task Manager standardized error responses
- Generator-based task processing
- Lazy generator pipelines

---

## ✅ Day 19

### DSA

- Intervals
- Sorting + Merging
- Interval overlap detection
- Greedy interval processing

### Python

- OOP Review
- Composition vs Inheritance
- SOLID-oriented design
- Single Responsibility Principle
- Open/Closed Principle
- Liskov Substitution Principle
- Interface Segregation Principle
- Dependency Inversion Principle

### SQL

- Transactions
- COMMIT
- ROLLBACK
- SAVEPOINT
- Practical transaction scenarios
- Transaction boundaries
- Concurrent update considerations

### LeetCode

- Merge Intervals
- Insert Interval
- Non-overlapping Intervals

### Backend

- API Documentation
- OpenAPI
- Swagger concepts
- API contracts
- Request/response schemas

### System Design

- Idempotency
- Idempotency Keys
- Duplicate Request Handling
- Retry-safe APIs

### Generative AI

- AI Agents
- Tool Calling
- Agent Loop
- Agent State
- Tool Validation
- Guardrails

---

## ✅ Day 20

### DSA

- Recursion
- Backtracking fundamentals

### Python

- OOP design exercise
- Abstract interfaces
- Dependency inversion

### SQL

- Task Manager database design

### LeetCode

- Subsets
- Permutations
- Combination Sum

### Backend

- Flask application factory
- Configuration separation

### System Design

- Service boundaries
- Modular monolith

### Project

- Task Manager production-style refactor

---

## ✅ Day 21

**Date:** 21 August 2026
**Phase:** Backend Engineering

Day 21 introduces the first Django fundamentals while continuing the roadmap's
backtracking, asynchronous I/O, ORM trade-off, and modular-architecture work.

### Blueprint Scope

| Track | Day 21 focus |
|---|---|
| DSA | Backtracking — pruning; state restoration |
| Python | Async Flask patterns; async I/O concepts |
| SQL | ORM vs raw SQL trade-offs |
| LeetCode | Letter Combinations of a Phone Number; Word Search |
| Backend | Django fundamentals; project/app structure |
| System Design | Monolith to modular monolith |
| Project | Start URL Shortener — requirements + schema |

The day is intentionally focused on these topics and does not introduce unrelated
major concepts.

### Deliverables

- `dsa/recursion/letter_combinations.py`
- `dsa/recursion/word_search.py`
- `python/async_flask_patterns.py`
- `sql/orm_vs_raw_sql.md`
- `backend/django_fundamentals.md`
- `system-design/monolith_to_modular_monolith.md`
- `projects/url-shortener/README.md`
- `projects/url-shortener/schema.sql`

### Formatting Standard

Markdown documentation uses:

- Clear heading hierarchy
- Fenced code blocks with language identifiers
- Tables for structured comparisons
- Short paragraphs and focused sections
- ASCII diagrams fenced as `text`
- Consistent terminology and file references

Python and SQL files are formatted as executable examples rather than
pseudo-code disguised as plain text.

---

## Repository Organization

| Directory       | Purpose                                            |
| --------------- | -------------------------------------------------- |
| `dsa`           | Data Structures, Algorithms and interview problems |
| `python`        | Core and advanced Python concepts                  |
| `backend`       | Flask applications and backend development         |
| `sql`           | SQL concepts with practical queries                |
| `system-design` | Core system design concepts                        |
| `genai`         | Generative AI and LLM fundamentals                 |
| `projects`      | Incremental backend project development            |
| `leetcode`      | Progress tracker for solved interview problems     |

---

## Learning Strategy

Every topic in this repository follows the same workflow:

1. Learn the underlying concept.
2. Take structured notes for revision.
3. Implement the concept with clean, readable code.
4. Solve interview-oriented problems.
5. Continuously improve existing implementations as new concepts are learned.

This approach ensures that concepts are not only understood but also applied in practical scenarios.

---

## ✅ Day 22

### DSA

- Binary Trees — DFS Patterns
- Recursive State

### Python

- AsyncIO HTTP workloads
- AsyncIO database workload concepts
- Concurrent I/O orchestration

### SQL

- Django ORM Basics
- Models
- QuerySets
- Querying and filtering

### LeetCode

- Diameter of Binary Tree
- Balanced Binary Tree
- Path Sum

### Backend

- Django Models
- Django Migrations
- Django Admin

### System Design

- Database-per-Service

### Project

- URL Shortener Django Model
- Initial Django Migration
- Django Admin Registration

---

## ✅ Day 23

### DSA

- Binary Search Trees — successor/predecessor patterns

### Python

- Packaging
- Virtual environments
- Dependency management

### SQL

- Django ORM querying
- `select_related()`
- `prefetch_related()`

### LeetCode

- Lowest Common Ancestor of a BST
- Kth Smallest Element in a BST

### Backend

- Django REST Framework fundamentals
- Serializers

### System Design

- Service communication — REST vs async messaging

### Project

- URL Shortener DRF serializers
- URL Shortener DRF endpoints

---

## ✅ Day 24

### DSA

- Graphs — Topological Sort

### Python

- Configuration management
- Environment variables
- Secrets handling

### SQL

- ORM performance
- N+1 query problem

### LeetCode

- Course Schedule II
- Alien Dictionary

### Backend

- DRF ViewSets
- Routers
- Permissions

### System Design

- Synchronous vs asynchronous workflows

### Project

- URL Shortener validation
- Consistent API responses

---

## Next Topics

- Kafka
- AI Agents
- Model Context Protocol (MCP)
- Docker
- Deployment

---

## ✅ Day 25

### DSA

- Graphs — Union-Find / Disjoint Set Union (DSU)

### Python

- Debugging
- Profiling basics
- Reading tracebacks effectively

### SQL

- Transactions through Django ORM

### LeetCode

- Number of Provinces
- Redundant Connection
- Accounts Merge

### Backend

- Django authentication
- Sessions
- Permissions

### System Design

- Message queues — why and when

### Project

- URL Shortener authentication
- URL Shortener admin/ownership

---

## ✅ Day 26

### DSA

- Sorting — merge sort
- Sorting — quicksort
- Sorting stability

### Python

- Performance profiling
- `timeit`
- `cProfile` concepts

### SQL

- Indexing in Django and relational databases

### LeetCode

- Sort an Array
- Kth Largest Element in an Array — revision

### Backend

- FastAPI fundamentals
- Routing
- Dependency injection

### System Design

- Queue semantics
- At-least-once delivery

### Project

- URL Shortener FastAPI comparison implementation

---

## ✅ Day 27

### DSA

- Greedy algorithms

### Python

- FastAPI typing
- Pydantic models

### SQL

- PostgreSQL-oriented features
- JSON and JSONB fields

### LeetCode

- Best Time to Buy and Sell Stock
- Jump Game
- Gas Station

### Backend

- FastAPI validation
- Response models
- Dependency injection

### System Design

- Event-driven architecture

### GenAI

- LangChain + FastAPI integration

### Project

- URL Shortener FastAPI validation, response models, and dependency injection

---

## ✅ Day 28

### DSA

- Binary Search on Answer

### Python

- Async FastAPI
- Async endpoints
- Async concurrency
- Avoiding blocking work in async request handlers

### SQL

- Advanced pagination
- Keyset/cursor pagination
- Stable ordering
- Query and filtering patterns

### LeetCode

- Koko Eating Bananas
- Capacity To Ship Packages Within D Days

### Backend

- FastAPI authentication
- OAuth2 bearer-token concepts
- JWT concepts

### System Design

- Event-driven architecture trade-offs
- Synchronous vs event-driven communication
- Queue vs event-stream considerations

### Project

- URL Shortener async FastAPI endpoint

---

## ✅ Day 29

### DSA

- Prefix sums
- Difference arrays
- Prefix/suffix product pattern

### Python

- Testing async code
- `AsyncMock`
- Await assertions
- Mocking asynchronous dependencies

### SQL

- Database migration strategy
- Expand-and-contract migrations
- Backward-compatible schema changes
- Safe backfills and constraint rollout

### LeetCode

- Product of Array Except Self
- Range Sum Query - Immutable

### Backend

- FastAPI API testing
- `TestClient`
- Dependency overrides
- Request validation and error-response testing

### System Design

- Schema evolution
- Backward compatibility
- Expand-and-contract design
- Rolling-deployment compatibility

### Project

- URL Shortener complete FastAPI test suite
- Isolated dependency overrides
- Create, list, retrieve, validation, and 404 API tests

---

## Day 30 — Backend Engineering Review

Day 30 consolidates the Backend Engineering phase through a cross-track review
of the patterns introduced from Days 11–29.

### Review Focus

- DSA pattern review from Days 11–29
- Python review: AsyncIO, typing, packaging, and testing
- SQL review: transactions, indexes, normalization, and optimization
- Mixed timed LeetCode practice
- Flask vs Django vs FastAPI framework selection
- Backend architecture review
- URL Shortener milestone and README consolidation

The URL Shortener project now has the complete Day 21–29 learning sequence
represented in the repository, including Django/DRF, FastAPI, authentication,
async endpoints, migrations, and API tests.

Day 30 serves as the consolidation checkpoint before the roadmap moves into
Databases & Distributed Systems on Day 31.

---

## Day 31 — Databases & Distributed Systems

Day 31 begins the Databases & Distributed Systems phase.

### DSA

- Advanced Dynamic Programming
- 0/1 Knapsack pattern
- Subset-sum transformation
- 1D DP space optimization

### Python

- Concurrency review
- Race conditions
- Thread safety
- `Lock`
- `RLock`
- `Condition`

### SQL

- Transaction isolation levels
- Dirty reads
- Non-repeatable reads
- Phantom reads
- PostgreSQL isolation behavior

### LeetCode

- Partition Equal Subset Sum
- Coin Change

### Backend

- Database connection pooling
- Pool lifecycle
- Pool exhaustion and saturation
- Connection reuse

### System Design

- Database connection pooling
- Pool sizing
- Saturation
- Application/database capacity relationship

### Project

- Expense Tracker API requirements
- Expense data and API boundaries
- Planned database and CRUD milestone for Day 32

Day 31 marks the transition from the Backend Engineering phase into the
Databases & Distributed Systems phase.

---

## Day 32 — Databases & Distributed Systems

Day 32 continues the Databases & Distributed Systems phase with concurrency,
deadlocks, ORM sessions, distributed coordination, and the first Expense
Tracker database implementation.

### DSA

- Advanced Dynamic Programming
- Subsequence/state DP
- Longest Increasing Subsequence
- Decode Ways

### Python

- Thread safety
- `Lock`
- `RLock`
- `Condition`
- Shared-state synchronization

### SQL

- Deadlocks
- Deadlock detection
- Consistent lock ordering
- Deadlock avoidance

### LeetCode

- Longest Increasing Subsequence
- Decode Ways

### Backend

- SQLAlchemy 2.x ORM
- Session lifecycle
- Commit and rollback
- Flush and refresh
- Explicit transaction boundaries

### System Design

- Distributed locks
- Lock ownership
- Lease / TTL
- Failure handling
- Database locks vs distributed locks

### Project

- Expense Tracker relational schema
- SQLAlchemy CRUD layer
- Category/date filtering
- Stable pagination
- Explicit transaction ownership

Day 32 extends the Expense Tracker from requirements into a working database
schema and CRUD foundation while continuing the concurrency and distributed
systems track.

---

## Day 33 — Databases & Distributed Systems

Day 33 continues the Databases & Distributed Systems phase with Dynamic
Programming state reduction, multiprocessing, query-plan analysis, background
jobs, worker queues, and Expense Tracker aggregation.

### DSA

- Dynamic Programming state reduction
- Unique Paths II
- House Robber II

### Python

- Multiprocessing pools
- Inter-process queues
- Process boundaries
- Process lifecycle

### SQL

- Query-plan reading
- Join strategies
- Index usage
- Composite and join-column indexes

### LeetCode

- Unique Paths II
- House Robber II

### Backend

- Background jobs
- Producer/worker boundaries
- In-process job queues
- Background processing lifecycle

### System Design

- Worker queues
- Producer/consumer architecture
- Retries and dead-letter handling
- Worker scaling and queue monitoring

### Project

- Expense Tracker background aggregation
- Date-range aggregation
- Category-level totals
- Worker-oriented separation of aggregation work

Day 33 extends the Expense Tracker database foundation with an asynchronous
aggregation workload while continuing the distributed-systems focus on worker
capacity, queue semantics, and reliable background processing.

---

## Day 34 — Databases & Distributed Systems

Day 34 continues the Databases & Distributed Systems phase with graph
shortest paths, asynchronous queues, database partitioning, job scheduling,
and asynchronous Expense Tracker processing.

### DSA

- Graph shortest paths
- Dijkstra
- Bounded-stop shortest-path state

### Python

- `asyncio.Queue`
- Async producer/consumer pattern
- Queue backpressure through bounded queues
- Sentinel-based worker shutdown

### SQL

- Database partitioning
- Range partitioning
- Partition pruning
- Partition-local indexes

### LeetCode

- Network Delay Time
- Cheapest Flights Within K Stops

### Backend

- Job scheduling
- Delayed execution
- Priority ordering
- Scheduled-job lifecycle

### System Design

- Database partitioning
- Sharding vs partitioning
- Partition/shard key selection
- Hot partitions and hot shards
- Cross-partition and cross-shard queries

### Project

- Expense Tracker asynchronous processing
- Async producer/consumer boundary
- Background aggregation job submission
- Keeping blocking handlers out of the event loop

Day 34 extends the Expense Tracker toward asynchronous processing while adding
partitioning and sharding concepts for database scale.

---

## Day 35 — Databases & Distributed Systems

Day 35 continues the Databases & Distributed Systems phase with minimum
spanning trees, concurrency testing, read replicas, application caching, and
an Expense Tracker caching layer.

### DSA

- Minimum spanning tree
- Kruskal's algorithm
- Union-Find / DSU
- Cycle detection during MST construction

### Python

- Concurrency pitfalls
- Synchronization boundaries
- Deterministic concurrency testing
- `threading.Event`
- Mocking concurrent collaborators

### SQL

- Read replicas
- Read/write splitting
- Replication lag
- Read-after-write consistency
- Replica health and routing

### LeetCode

- Min Cost to Connect All Points

### Backend

- Application-level caching
- Cache-aside pattern
- TTL expiration
- Cache invalidation
- In-process vs shared caching

### System Design

- Read replicas
- Replication lag
- Consistency requirements
- Replica routing and fallback
- Replica monitoring

### Project

- Expense Tracker caching layer
- Cache-aside expense lookup
- Explicit cache invalidation
- Injectable cache boundary for future Redis integration

Day 35 extends the Expense Tracker with caching while connecting database
replication and application-level cache design to read scalability.

---

## Day 36 — Databases & Distributed Systems

Day 36 continues the Databases & Distributed Systems phase with tries,
serialization, full-text search, Redis caching, cache invalidation, and Redis
integration in the Expense Tracker.

### DSA

- Trie / prefix tree
- Trie node design
- Exact word lookup
- Prefix lookup
- Wildcard search with DFS

### Python

- JSON serialization
- `json.dumps()` and `json.loads()`
- Pickle serialization concepts
- Schema-oriented deserialization
- Security risks of untrusted pickle data

### SQL

- PostgreSQL full-text search
- `tsvector`
- `tsquery`
- GIN indexes
- Relevance ranking with `ts_rank()`

### LeetCode

- Implement Trie (Prefix Tree)
- Design Add and Search Words Data Structure

### Backend

- Redis caching
- Cache-aside pattern
- TTL-based expiration
- Shared cache across application instances
- Cache key namespacing
- Cache invalidation

### System Design

- Cache invalidation
- TTL
- Cache stampede
- Request coalescing
- Stale-while-revalidate
- Cache failure and database fallback

### Project

- Expense Tracker Redis caching
- Redis-backed cache adapter
- JSON serialization of cached expenses
- TTL configuration
- Cache-aside reads
- Explicit cache invalidation

Day 36 extends the Expense Tracker from an application-level cache boundary
to a shared Redis-backed cache while introducing trie-based search and
production-oriented cache consistency patterns.

---

## Day 37 — Databases & Distributed Systems

Day 37 continues the Databases & Distributed Systems phase with monotonic
stacks, distributed logging, database observability, structured request
logging, distributed tracing, and Expense Tracker observability.

### DSA

- Monotonic stack
- Next-greater-element pattern
- Decreasing stack of indexes
- O(N) stack-based scans

### Python

- Logging for distributed applications
- JSON log formatting
- Correlation IDs
- `ContextVar` request context
- Exception context in logs
- Avoiding sensitive data in log records

### SQL

- PostgreSQL database observability
- `pg_stat_statements`
- Mean and total query execution time
- Rows-per-call analysis
- Slow-query logging concepts
- Observability windows and statistics reset

### LeetCode

- Daily Temperatures
- Next Greater Element I

### Backend

- Structured JSON logging
- Correlation ID propagation
- Request lifecycle logging
- Safe request metadata
- Connecting application logs to database and tracing signals

### System Design

- Distributed tracing
- Trace IDs and span IDs
- Parent/child spans
- Trace-context propagation
- Sampling
- Logs, metrics, and traces as complementary signals

### Project

- Expense Tracker structured observability
- Correlation IDs
- Request timing
- JSON log events
- Safe bounded request metadata

Day 37 adds the observability layer needed to connect application behavior,
database performance, and distributed request paths.

---

## Day 38 — Databases & Distributed Systems

Day 38 continues the Databases & Distributed Systems phase with heap/greedy
problem solving, custom exception taxonomy, concurrent-write integrity,
service-level error handling, retry strategies, and Expense Tracker
reliability.

### DSA

- Heap + greedy combined
- Max-heap scheduling
- Greedy cooldown scheduling
- Greedy character placement

### Python

- Error taxonomy
- Custom exception hierarchies
- Domain vs dependency failures
- Retryable vs non-retryable errors
- Safe error payloads

### SQL

- Data integrity under concurrent writes
- Unique constraints and idempotency keys
- Row-level locking with `FOR UPDATE`
- Optimistic concurrency with version checks
- Serializable transactions

### LeetCode

- Task Scheduler
- Reorganize String

### Backend

- Robust error handling across services
- Stable service-level error contracts
- Dependency failure translation
- Safe client-facing errors
- Internal exception logging without leaking implementation details

### System Design

- Retryable vs non-retryable failures
- Exponential backoff
- Jitter
- Retry budgets and deadlines
- Idempotency
- Retry storms

### Project

- Expense Tracker reliability layer
- Bounded retries
- Exponential backoff with jitter
- Explicit transient dependency errors
- Injectable sleep/randomness for deterministic testing

Day 38 adds reliability boundaries that connect concurrent database integrity,
service error contracts, and controlled recovery from transient failures.

---

## Day 39 — Databases & Distributed Systems

Day 39 continues the Databases & Distributed Systems phase with mixed DSA
review, clean architecture boundaries, database design review, service and
repository separation, resilience patterns, and an Expense Tracker architecture
refactor.

### DSA

- Mixed medium set across trees, graphs, and Dynamic Programming
- Binary tree traversal review
- Graph traversal review
- Dynamic Programming state-transition review

### Python

- Clean architecture boundaries
- Domain/application/infrastructure separation
- Dependency inversion through protocols
- Dependency injection at application boundaries

### SQL

- Database design review
- Keys and constraints
- Index selection and composite index order
- Query-plan review with `EXPLAIN (ANALYZE, BUFFERS)`
- Transaction-boundary review

### LeetCode

- Binary Tree Level Order Traversal
- Number of Islands
- Coin Change

### Backend

- Service layer responsibilities
- Repository layer responsibilities
- Repository interfaces and dependency injection
- Keeping persistence details outside application rules

### System Design

- Circuit breakers
- Closed, open, and half-open states
- Bulkheads and resource isolation
- Interaction between retries, deadlines, and circuit breakers

### Project

- Expense Tracker architecture refactor
- Explicit domain/service/repository boundaries
- Dependency injection for persistence
- Keeping application rules independent of the storage adapter

Day 39 refactors the Expense Tracker toward clearer architectural boundaries
while reviewing the database and distributed-systems decisions that support a
reliable backend.

---

## Day 40 — Databases & Distributed Systems Review

Day 40 is the monthly consolidation checkpoint for the Databases & Distributed
Systems phase.

### Review Focus

- DSA monthly review and timed assessment
- Python monthly review and timed assessment
- SQL monthly review and timed assessment
- Timed mixed LeetCode practice
- API and database integration review
- Distributed-systems review across scaling, reliability, caching, queues, and observability
- Expense Tracker milestone review

Day 40 intentionally adds no new major topic. The goal is to measure retention,
identify weak areas, and verify that the Expense Tracker integrates the backend,
database, caching, reliability, and observability patterns developed during
Days 31–39.

Day 40 closes the Databases & Distributed Systems phase before the roadmap moves
into Production Engineering on Day 41.

---

## Day 41 — Production Engineering

Day 41 begins the Production Engineering phase with containerization and
advanced weighted-graph review.

### DSA

- Weighted graph review
- Dijkstra's algorithm
- Minimax path cost
- Path With Minimum Effort
- Swim in Rising Water

### Python

- Dockerizing Python applications
- Python runtime images
- Dependency installation in containers
- Container startup behavior

### SQL

- PostgreSQL database containers
- Database initialization scripts
- Schema bootstrap
- Seed data

### LeetCode

- Path With Minimum Effort
- Swim in Rising Water

### Backend

- Docker fundamentals
- Images vs containers
- Dockerfile structure
- Container startup
- Port exposure

### System Design

- Containerized service architecture
- Stateless containers
- Externalized durable state
- Container failure model
- Resource boundaries

### Projects

- Dockerized Task Manager
- Added `projects/task-manager/Dockerfile`
- Added root `.dockerignore`

Day 41 starts the Production Engineering phase. Docker Compose, CI/CD,
deployment, monitoring, security, and incident handling are intentionally
covered in later days.

---

## Day 42 — Production Engineering

Day 42 expands containerization into a reproducible multi-container local
environment.

### DSA

- Dynamic Programming mixed review
- Word Break
- Coin Change II

### Python

- Docker Compose
- Service dependencies
- Environment-based configuration
- Container networking
- Health checks

### SQL

- Database migrations in containers
- Migration version tracking
- Idempotent migration steps
- Initialization and migration ordering

### LeetCode

- Word Break
- Coin Change II

### Backend

- Docker Compose for Flask + PostgreSQL + Redis
- Service-name based networking
- Health checks
- Persistent database volumes

### System Design

- Local distributed environment
- Application/database/cache boundaries
- Independent container failure
- Local orchestration considerations

### Projects

- Extended the containerized stack with Docker Compose
- Added PostgreSQL and Redis services
- Added container migration example
- Preserved the existing Task Manager Docker image and application logic

Practical implementation:

`docker-compose.yml`

Day 42 builds on Day 41 containerization and prepares the repository for the
CI/CD and deployment topics that follow.

---

## Day 43 — Production Engineering

Day 43 introduces continuous integration and production-oriented configuration
separation while reviewing sliding-window and two-pointer interview patterns.

### DSA

- Sliding window review
- Two pointers review
- Longest Substring Without Repeating Characters
- Minimum Size Subarray Sum
- 3Sum

### Python

- Environment/configuration separation
- Environment variables
- Immutable settings objects
- Keeping runtime configuration outside source code

### SQL

- Production schema migration practices
- Migration version tracking
- Idempotent additive migrations
- Transactional migration boundaries
- Expand-and-contract migration thinking

### LeetCode

- Longest Substring Without Repeating Characters
- Minimum Size Subarray Sum
- 3Sum

### Backend

- CI basics
- Python linting
- Automated tests
- Docker build validation
- GitHub Actions workflow basics

### System Design

- CI/CD pipeline architecture
- CI vs CD
- Pipeline stages and artifact flow
- Deployment and health-check boundaries

### Projects

- Added repository CI checks
- Added Ruff linting
- Added automated pytest execution
- Added Docker image build validation

Practical implementation:

`.github/workflows/ci.yml`

Day 43 establishes the automated quality gate that later deployment and production
readiness work can build upon.

---

## Day 44 — Production Engineering

Day 44 extends the production-engineering phase into packaging, recovery,
GitHub Actions, and deployment strategy.

### DSA

- Binary search review
- Rotated sorted arrays
- Binary-search boundary finding
- Interval intersections

### Python

- Packaging and reproducible builds
- Project metadata
- Dependency pinning
- Build artifacts
- Clean-environment verification

### SQL

- Backup and restore concepts
- RPO and RTO
- Point-in-time recovery
- Restore testing
- Backup retention and security

### LeetCode

- Search in Rotated Sorted Array
- Find First and Last Position of Element in Sorted Array
- Interval List Intersections

### Backend

- GitHub Actions CI/CD
- Test coverage in CI
- Workflow/job/step structure
- Artifact and secret management
- Deployment guardrails

### System Design

- Rolling deployments
- Blue/green deployments
- Canary deployments
- Rollback and compatibility considerations

### Projects

- Extended CI with test coverage
- Added `pytest-cov`
- Documented the CI/CD delivery path

Practical implementation:

`.github/workflows/ci.yml`

Day 44 builds on Day 43's CI quality gate and prepares the repository for later
deployment, monitoring, and production-readiness work.

---

## Day 45 — Production Deployment Fundamentals

Day 45 moves the repository from CI/CD preparation into deployment-ready
application serving.

### DSA

- Hashing + prefix sums review
- Prefix-state frequency maps
- Balance and remainder normalization

### Python

- Application configuration for deployment
- Environment-driven runtime settings
- Production debug safeguards

### SQL

- Connection pooling
- Production database connection budgets
- Active connection monitoring

### LeetCode

- Subarray Sum Equals K
- Contiguous Array
- Subarray Sums Divisible by K

### Backend

- Deployment fundamentals
- WSGI and ASGI
- Gunicorn production serving

### System Design

- Reverse proxy + application servers
- Upstream routing and timeouts
- Graceful shutdown

### Projects

- Made the Task Manager Docker image deployment-ready
- Added a WSGI entry point
- Added Gunicorn production startup
- Documented runtime deployment configuration

---

## Day 46 — Production Observability

Day 46 adds the monitoring layer needed to operate the deployment-ready Task
Manager reliably.

### DSA

- Lowest Common Ancestor of a Binary Tree
- Binary Tree Right Side View
- Word Ladder

### Python

- Structured JSON logging
- Request latency metrics
- Error and status-code counters

### SQL

- Query monitoring with `pg_stat_statements`
- Slow-query investigation
- Query frequency and result-size monitoring

### LeetCode

- Lowest Common Ancestor of a Binary Tree
- Binary Tree Right Side View
- Word Ladder

### Backend

- Monitoring
- Liveness checks
- Readiness checks
- Dependency-aware health status

### System Design

- Observability through logs, metrics, and traces
- Correlation across service boundaries
- Actionable monitoring and alerting

### Projects

- Added Task Manager liveness and readiness checks
- Added structured JSON logging support
- Added health-check tests

---

## Day 47 — Production Security

Day 47 adds security controls across the Python service, API boundary, database
access layer, system-design model, and Task Manager project.

### DSA

- Backtracking review
- Constraint tracking
- Pruning
- State restoration

### Python

- Cryptographically secure token generation
- One-way hashing for non-secret identifiers
- Constant-time comparison
- Production secret validation

### SQL

- Least-privilege database roles
- Schema and table grants
- Sequence privileges
- Default privileges for future objects

### LeetCode

- N-Queens
- Combination Sum II
- Palindrome Partitioning

### Backend

- API input validation
- Explicit CORS allow-lists
- CSRF concepts
- Security response headers
- Secret-handling boundaries

### System Design

- Security boundaries
- Trust boundaries
- Threat modeling
- Spoofing, tampering, information disclosure, and denial-of-service controls

### Projects

- Added a Task Manager security hardening layer
- Added CORS allow-list handling
- Added CSRF checks for cookie-authenticated state-changing requests
- Added production secret validation
- Added baseline browser security headers
- Added security-focused tests

---

## Day 48 — Dependency and Query Security

Day 48 extends production security into dependency supply-chain controls,
secure database query construction, and runtime secrets management.

### DSA

- Greedy + heap review
- Heap-based candidate selection
- Greedy replacement strategies

### Python

- Dependency version pinning
- Reproducible dependency installation
- Unpinned dependency detection
- Vulnerability scanning with `pip-audit`

### SQL

- Secure query patterns
- Parameterized values
- Safe pagination parameters
- Dynamic identifier allow-lists

### LeetCode

- IPO
- Furthest Building You Can Reach
- Maximum Performance of a Team

### Backend

- Dependency pinning
- Dependency vulnerability scanning
- CI enforcement of the pinned dependency set

### System Design

- Runtime secret injection
- Managed secret stores
- Service-specific access
- Secret rotation and revocation
- Secret access auditing

---

## Day 49 — Production Incident Handling & Recovery

Day 49 closes the Production Engineering phase with a full mixed DSA assessment
and a production-incident response workflow.

### DSA

- Full mixed timed set
- Maximum Subarray
- Longest Palindromic Substring
- Binary Tree Zigzag Level Order Traversal
- LRU Cache

### Python

- Production debugging workflow
- Symptom and hypothesis tracking
- Evidence collection
- Safe exception summaries
- Timing and traceback capture

### SQL

- Production troubleshooting
- Active-session inspection
- Long-running query investigation
- Lock and blocker analysis
- Transaction-age checks

### LeetCode

- Maximum Subarray
- Longest Palindromic Substring
- Binary Tree Zigzag Level Order Traversal
- LRU Cache

### Backend

- Incident handling
- Incident lifecycle states
- Mitigation and recovery
- Rollback decision boundaries
- Incident runbook structure

### System Design

- Failure scenarios
- Rollback decisions
- Recovery modes
- Failure containment
- Incident runbooks

### Projects

- Added Expense Tracker failure simulation
- Added controlled dependency-failure scenario
- Added rollback decision recording
- Added recovery-mode transitions
- Added failure-simulation tests

Day 49 completes the Production Engineering phase before the roadmap moves into GenAI Engineering on Day 51.

---

## Day 50 — Production Readiness Review

Day 50 is the Production Engineering consolidation checkpoint. It reviews the
weak areas identified across the phase and verifies that the Expense Tracker is
documented as a production-oriented backend project.

### Review Focus

- DSA review and weak-area repair
- Python review and weak-area repair
- SQL review and weak-area repair
- Timed LeetCode assessment
- Backend production-readiness review
- System-design production-readiness review
- Expense Tracker milestone review and documentation

Day 50 intentionally adds no new major technology. The goal is to consolidate
Days 41–49, repair weak areas, and verify that deployment, observability,
security, reliability, incident handling, and recovery concerns are represented
across the repository.

Day 50 closes the Production Engineering phase before the roadmap moves into GenAI Engineering on Day 51.

---

## Day 51 — LangChain Architecture + LLM Backend Integration

Day 51 starts the GenAI Engineering phase.

### DSA

- Added `arrays/product_of_array_except_self.py`
- Added `binary_search/search_a_2d_matrix.py`
- Added `dynamic_programming/longest_palindromic_subsequence.py`

### Python

- Added asynchronous HTTP/API integration review

### Backend

- Added provider-neutral LLM API integration patterns

### SQL

- Added RAG metadata and parameterized retrieval-query patterns

### System Design

- Added AI-enabled backend architecture and LLM dependency boundaries

### GenAI

- Added LangChain architecture notes
- Added a Prompt → Model → Output Parser composition example

Day 51 marks the transition from Production Engineering into GenAI Engineering
while keeping the backend, SQL, and system-design work aligned with AI-enabled
service development.

---

## Day 52 — Embeddings, Vector Retrieval & Streaming

Day 52 continues the GenAI Engineering phase by connecting embeddings and vector
retrieval with streaming backend responses.

### DSA

- Added `sliding_window/minimum_window_substring.py`
- Added `sliding_window/longest_repeating_character_replacement.py`
- Added `hashing/subarrays_with_k_different_integers.py`

### Python

- Added synchronous and asynchronous streaming response patterns
- Added Server-Sent Events formatting example

### SQL

- Added document/chunk/embedding data model for vector search
- Added JSONB metadata filtering and tenant-aware retrieval patterns
- Added pgvector HNSW index example

### LeetCode

- Minimum Window Substring
- Longest Repeating Character Replacement
- Subarrays with K Different Integers

### Backend

- Added FastAPI streaming responses
- Added Server-Sent Events example
- Added incremental response producer patterns

### System Design

- Added streaming architecture
- Covered SSE, HTTP streaming, WebSockets, backpressure, disconnects, and scaling

### GenAI

- Added embeddings + vector retrieval pipeline notes
- Added provider/storage boundaries for embedding and vector-search components

Day 52 keeps the GenAI work aligned with backend engineering by treating
embeddings, retrieval, and streaming as explicit service boundaries rather than
tightly coupled implementation details.

---

## Day 53 — RAG API Design and Retrieval Pipeline

Day 53 connects RAG retrieval concepts to an API boundary and a bounded
online-serving architecture.

### DSA

- Focused on tree and graph patterns; the blueprint calls for three
  tree/graph interview problems.

### Python

- Added async streaming concepts with async generators, cooperative
  cancellation, and a bounded producer/consumer queue in
  `python/async_streaming_concepts.py`.

### SQL

- Added tenant-aware document metadata filters and JSONB query examples in
  `sql/rag_metadata_query_patterns.sql`.

### Backend

- Added a provider-neutral RAG API boundary in `backend/rag_api.py`.

### System Design

- Added the online RAG query, retrieval, reranking, context, and generation
  flow in `system-design/rag-system-architecture.md`.

### GenAI

- Added dependency-free chunking, lexical candidate retrieval, reranking, and
  bounded context construction in `genai/rag_retrieval_pipeline.py`.

---

## Day 54 — RAG Evaluation + Offline Ingestion

Day 54 continues the GenAI Engineering phase by evaluating RAG quality and
separating offline ingestion work from online serving.

### DSA

- Reused `dynamic_programming/coin_change.py`
- Reused `dynamic_programming/decode_ways.py`
- Reused `dynamic_programming/word_break.py`

### Python

- Extended background-task patterns for AI workloads
- Kept long-running ingestion work outside the request path

### SQL

- Added versioned RAG evaluation dataset storage
- Added expected-source and evaluation-result tables
- Added retrieval, answer-quality, latency, and token-usage fields

### LeetCode

- Coin Change
- Decode Ways
- Word Break

### Backend

- Added a provider-neutral RAG ingestion service
- Added chunking, embedding, and persistence boundaries

### System Design

- Added offline ingestion vs online serving architecture
- Covered queues, versioning, independent scaling, and failure isolation

### GenAI

- Expanded RAG evaluation notes
- Covered retrieval metrics, answer quality, test sets, and regression analysis

Day 54 keeps evaluation reproducible while ensuring expensive ingestion work is
handled asynchronously rather than inside the online query path.

---

## Day 55 — AI Agents + Tool Calling

Day 55 continues the GenAI Engineering phase by introducing bounded agent
execution, tool-calling API patterns, and agent architecture.

### DSA

- Added Restore IP Addresses
- Added Generate Parentheses
- Added Combination Sum III
- Reinforced backtracking, pruning, and state restoration

### Python

- Added provider-neutral tool execution patterns
- Added tool registration, allowlists, validation, and application-owned execution

### SQL

- Added agent run tracking
- Added tool-call and tool-result audit tables
- Added indexes for session, run, and tool-status lookups

### LeetCode

- Restore IP Addresses
- Generate Parentheses
- Combination Sum III

### Backend

- Added structured tool-calling API boundaries
- Added tool request validation and allowlist checks
- Added stable tool-result response envelopes

### System Design

- Added AI agent architecture
- Covered orchestration, planning, state, guardrails, failure handling, and
  stateless scaling

### GenAI

- Expanded AI agent notes
- Covered planning, tools, state, guardrails, and stopping conditions

Day 55 keeps agentic workflows bounded by making the application responsible
for tool validation, authorization, execution, and observability.

---

## Day 56 — Agent Memory, Async Orchestration & Heap/Greedy

Day 56 continues the GenAI Engineering phase by connecting asynchronous agent
execution with durable conversation state and explicit context management.

### DSA

- Added Kth Smallest Element in a Sorted Matrix
- Added Meeting Rooms II
- Added Minimum Number of Refueling Stops
- Reinforced heap-backed greedy selection

### Python

- Added asynchronous agent/tool orchestration
- Added async tool registry
- Added bounded concurrent tool execution
- Added per-tool failure handling

### SQL

- Added agent session persistence
- Added ordered conversation messages
- Added versioned context snapshots
- Added tenant/session indexes

### LeetCode

- Kth Smallest Element in a Sorted Matrix
- Meeting Rooms II
- Minimum Number of Refueling Stops

### Backend

- Added provider-neutral agent backend service
- Added session history loading and persistence
- Added agent runtime abstraction
- Added stable agent request/response boundaries

### System Design

- Added stateful vs stateless AI service architecture
- Covered shared session state, scaling, context loading, failure recovery,
  and long-running agent execution

### GenAI

- Added agent memory and context-management notes
- Covered conversation history, summarization, long-term memory, workflow
  state, context budgets, and selective memory retrieval

Day 56 treats agent memory as an explicit backend capability: durable state is
persisted outside the model, while each model invocation receives bounded,
relevant, and authorized context.

---

## Day 57 — MCP Fundamentals, Search Patterns & Tool Boundaries

Day 57 continues the GenAI Engineering phase by introducing Model Context
Protocol (MCP) fundamentals and connecting protocol capabilities to backend
service boundaries.

### DSA

- Added Find Minimum in Rotated Sorted Array
- Added Time Based Key-Value Store
- Added Search a 2D Matrix II
- Reinforced binary-search boundaries and interval reasoning

### Python

- Added MCP-style client/server concepts
- Added tool and resource definitions
- Added capability discovery
- Added structured tool and resource operations

### SQL

- Added MCP server metadata
- Added tool metadata and input schemas
- Added resource metadata and URIs
- Added tenant-aware capability discovery indexes

### LeetCode

- Find Minimum in Rotated Sorted Array
- Time Based Key-Value Store
- Search a 2D Matrix II

### Backend

- Added MCP-enabled backend adapter concept
- Added explicit tool and resource registries
- Added application-owned validation and execution boundaries

### System Design

- Added tool/resource boundary architecture
- Covered authorization, tenant isolation, reliability, observability, and
  horizontal scaling

### GenAI

- Added Model Context Protocol fundamentals
- Covered client/server flow, discovery, tools, resources, and security
- Compared MCP-style integration with direct API integration

Day 57 treats MCP as a protocol boundary around explicit application
capabilities rather than as a replacement for backend authentication,
authorization, service design, or reliability controls.

---

## Day 58 — AI Reliability, Testing & Safe Tool Use

Day 58 continues the GenAI Engineering phase by connecting testing, evaluation
storage, AI-service reliability, and safe model/tool boundaries.

### DSA

- Added 3Sum
- Added Validate Binary Search Tree
- Added Pacific Atlantic Water Flow
- Reinforced mixed-pattern recognition across arrays, trees, and graphs

### Python

- Added provider-neutral testing patterns for LLM integrations
- Added deterministic fake clients
- Added request and response validation

### SQL

- Added evaluation dataset and case storage
- Added evaluation run and per-case result storage
- Added model, pipeline, latency, token, and pass/fail tracking

### LeetCode

- 3Sum
- Validate Binary Search Tree
- Pacific Atlantic Water Flow

### Backend

- Added AI service testing boundaries
- Added deterministic provider doubles
- Added explicit success and provider-failure test paths

### System Design

- Added AI reliability and fallback strategies
- Covered timeouts, retries, circuit breakers, graceful degradation, and
  stable error categories

### GenAI

- Added prompt-injection and safe-tool-use notes
- Covered data boundaries, authorization, tool allowlists, validation, and
  output handling

Day 58 keeps AI capabilities testable and reliable while treating model output
and external content as untrusted inputs that must remain behind application-owned
security and authorization boundaries.

---

## Day 59 — AI Cost, Performance & Rate Limiting

Day 59 continues the GenAI Engineering phase by connecting AI API economics
with backend performance and operational controls.

### DSA

- Added Maximum Product Subarray
- Added Decode String
- Added Find Peak Element
- Reinforced mixed-pattern recognition across arrays, strings, and binary search

### Python

- Added AI API latency measurement
- Added token-based cost estimation
- Added provider-neutral execution/model-selection policy
- Added cache-aware and context-size-aware decisions

### SQL

- Added AI usage-event storage
- Added token, latency, cache, status, and estimated-cost tracking
- Added model, tenant, and endpoint analytics queries

### LeetCode

- Maximum Product Subarray
- Decode String
- Find Peak Element

### Backend

- Added token-bucket rate limiting for AI endpoints
- Added per-client/tenant request keys
- Added token-aware request cost calculation

### System Design

- Added AI cost/performance architecture
- Covered model routing, token budgets, caching, rate limits, quotas,
  observability, capacity planning, and retry/fallback cost

### GenAI

- Added model-selection, latency, and token/cost trade-off notes
- Covered model routing, context budgeting, caching, batching, fallbacks,
  and workload-level evaluation

Day 59 treats AI cost and performance as explicit backend engineering
concerns: model selection, token usage, latency, rate limits, and spend should
be measurable and controlled without weakening authorization or tenant
boundaries.

---

## Day 60 — GenAI Engineering Review + RAG/Agent Prototype

Day 60 is the consolidation checkpoint for the GenAI Engineering phase. It
reviews the core interview and backend patterns covered through Day 59 while
building a small provider-neutral RAG/Agent prototype.

### Review Focus

- DSA review and weak-area repair
- Python review and weak-area repair
- SQL review and weak-area repair
- Timed LeetCode assessment
- AI backend review
- AI architecture and system-design review
- RAG/Agent prototype implementation and documentation

### Project

Added:

- `projects/rag-agent-prototype/rag_agent.py`
- `projects/rag-agent-prototype/README.md`

The prototype demonstrates a small retrieval-and-tool workflow without calling
an external model or vector database. It keeps retrieval, prompt context, tool
execution, and agent orchestration behind explicit boundaries so the prototype
can later be replaced with production providers.

Day 60 closes the GenAI Engineering phase before the roadmap moves into System
Design and LLD on Day 61.

---

## Day 61 — System Design & LLD: SOLID and Task Manager LLD

Day 61 begins the System Design & LLD phase with object-oriented design
principles and a focused Task Manager LLD review.

### DSA

- Reviewed LRU Cache as an object-oriented data-structure design
- Reviewed Design Add and Search Words Data Structure
- Focused on state ownership, invariants, interfaces, and composition

### Python

- Added SOLID principles in Python
- Added composition-over-inheritance examples
- Added protocol-based dependency boundaries

### SQL

- Added Task Manager schema-design exercise
- Added relational constraints for task status, priority, and dependencies
- Added indexes aligned with common project, assignee, and due-task access paths

### LeetCode

- LRU Cache
- Design Add and Search Words Data Structure

### Backend

- Added layered backend architecture example
- Separated presentation, application, domain, and infrastructure concerns
- Added repository-oriented dependency boundaries

### System Design

- Added LLD notes covering SOLID, composition, interfaces, and dependency
  inversion
- Connected object-level boundaries to scalable backend service design

### Project

- Added `projects/task-manager/lld_data_structures.py`
- Reviewed Task Manager domain data structures and dependency relationships
- Kept the LLD artifact separate from the existing production-oriented Flask
  implementation

Day 61 starts the System Design & LLD phase by turning SOLID and object-design
principles into explicit backend boundaries and a concrete Task Manager review.

---

## Day 62 — System Design & LLD: Factory and Strategy

Day 62 continues the System Design & LLD phase with reusable object-design
patterns and an Expense Tracker LLD increment.

### DSA

- OOP / graph review
- Reused existing graph implementations to reinforce state ownership and
  traversal boundaries

### Python

- Added Factory pattern example
- Added Strategy pattern example
- Covered explicit strategy registration and composition

### SQL

- Added Expense Tracker relational modeling exercise
- Covered normalized category/tag relationships, constraints, and access-path
  indexes

### LeetCode

- Clone Graph
- Course Schedule

### Backend

- Reviewed service/repository patterns
- Reinforced application-policy versus persistence boundaries
- Reused the existing `backend/service_repository.py` implementation

### System Design

- Added LLD notes for Factory and Strategy patterns
- Covered pattern composition, creation boundaries, interchangeable behavior,
  and abstraction trade-offs

### Project

- Added `projects/expense-tracker/lld_design.py`
- Applied Factory + Strategy to Expense Tracker reporting
- Kept the LLD artifact separate from existing production-oriented project
  layers

Day 62 extends the LLD phase by turning reusable object-design patterns into a
concrete backend-domain example without replacing earlier implementations.

---

## Day 63 — System Design & LLD: Observer and Adapter

Day 63 continues the System Design & LLD phase with event subscription,
external integration boundaries, dependency injection, and a Notification
Service LLD artifact.

### DSA

- Reviewed tree and recursion patterns
- Reused existing tree implementations for recursive traversal practice
- Focused on base cases, traversal state, and complexity

### Python

- Added Observer pattern example
- Added Adapter pattern example
- Covered subscription lifecycle and provider integration boundaries

### SQL

- Added Notification Service schema trade-off exercise
- Compared normalized delivery state with denormalized read-state trade-offs
- Added queue-oriented and recipient-oriented access-path indexes

### LeetCode

- Binary Tree Right Side View
- Path Sum II

### Backend

- Added constructor-based dependency injection example
- Added protocol-based repository and sender boundaries
- Kept application policy independent from concrete infrastructure

### System Design

- Added LLD notes for Observer and Adapter patterns
- Covered notification fan-out, external-provider isolation, and reliability
  boundaries

### Project

- Added `projects/notification-service/lld_design.py`
- Added `projects/notification-service/README.md`
- Applied Observer + Adapter to a notification-service workflow

Day 63 extends the LLD phase by connecting object-design patterns to a realistic
notification-service boundary while preserving the existing project work.

---

## Day 64 — System Design & LLD: HLD Requirements and URL Shortener

Day 64 transitions from LLD design patterns into high-level system design while
continuing graph interview practice and the URL Shortener project.

### DSA

- Added Graph Valid Tree
- Added Number of Connected Components in an Undirected Graph
- Reinforced connectivity, cycle detection, Union-Find, and DFS

### Python

- Added Builder pattern example
- Added Template Method pattern example
- Covered controlled construction, validation, fixed workflows, and overridable
  processing steps

### SQL

- Added database-per-service schema exercise
- Modeled URL Service and Identity Service ownership boundaries
- Avoided cross-service foreign keys and direct cross-service joins

### LeetCode

- Graph Valid Tree
- Number of Connected Components in an Undirected Graph

### Backend

- Added domain/service boundary example
- Added URL Shortener domain validation and repository contract
- Kept application policy separate from persistence

### System Design

- Added HLD requirements and capacity-estimation notes
- Covered functional and non-functional requirements
- Covered QPS, peak traffic, storage estimation, scaling, caching, and failure
  considerations

### Project

- Added `projects/url-shortener/hld_design.md`
- Added URL Shortener high-level architecture
- Documented create and redirect flows
- Documented service ownership, cache strategy, scaling, and failure modes

Day 64 bridges the LLD phase into HLD by taking the URL Shortener from
object/service boundaries to explicit requirements, capacity assumptions, and
scalable architecture.

---

## Day 65 — System Design & LLD: URL Shortener Deep Dive

Day 65 deepens the URL Shortener HLD while continuing the DP, Python, SQL, and
backend tracks.

### DSA

- Added Target Sum
- Added Best Time to Buy and Sell Stock with Cooldown
- Reinforced subset-sum transformation and state-machine DP

### Python

- Added legacy-code refactoring example
- Separated discount policy, tax calculation, and orchestration
- Preserved observable pricing behavior while improving testability

### SQL

- Added relational-database scaling exercise
- Covered index-first optimization, read replicas, replica lag, partitioning,
  and a measured path toward sharding

### LeetCode

- Target Sum
- Best Time to Buy and Sell Stock with Cooldown

### Backend

- Added explicit API versioning example
- Kept v1 stable while introducing a v2 response contract
- Shared domain logic while isolating representation changes at the API boundary

### System Design

- Added URL Shortener HLD deep dive
- Covered read/write flows, cache behavior, database scaling, consistency,
  failure modes, API evolution, and observability

### Project

- Added `projects/url-shortener/design_document.md`
- Converted the Day 64 HLD into an interview-ready design document
- Documented requirements, ownership, API contracts, scaling, reliability, and
  evolution strategy

Day 65 deepens the URL Shortener from a capacity-oriented HLD into a practical
architecture discussion that explicitly connects scaling decisions to measured
bottlenecks, consistency requirements, and API compatibility.

---

## Day 66 — System Design & LLD: Rate Limiter

Day 66 moves from the URL Shortener deep dive into a Rate Limiter HLD while
continuing mixed interview practice and backend compatibility design.

### DSA

- Reviewed **Merge Intervals**
- Reviewed **Number of Islands**
- Focused on mixed-pattern recognition rather than adding duplicate solutions

### Python

- Added clean-code and code-review checklist
- Covered correctness, readability, design, error handling, API boundaries,
  performance, testing, and review prioritization

### SQL

- Added caching/database interaction exercise
- Covered cache-aside reads, post-commit invalidation, TTLs, cache stampedes,
  negative caching, and replica-read considerations

### LeetCode

- Merge Intervals
- Number of Islands

### Backend

- Added API evolution and compatibility example
- Kept v1 stable while introducing a richer v2 response contract
- Added explicit deprecation and successor-version metadata

### System Design

- Added Rate Limiter HLD
- Covered token bucket, atomic shared state, policy modeling, failure modes,
  capacity planning, observability, and regional/global trade-offs

### Project

- Added `projects/rate-limiter/design_pseudocode.md`
- Added Rate Limiter design and token-bucket pseudocode
- Documented Redis-style atomic enforcement, HTTP behavior, failure policy, and
  interview explanation flow

Day 66 establishes the Rate Limiter as the next scalable-service design
milestone while keeping compatibility, caching, and code-quality concerns
explicit at the implementation boundaries.

---

## Day 67 — System Design & LLD: Notification System

Day 67 moves from the Rate Limiter into a multi-channel Notification System HLD
while continuing mixed interview practice and event-driven backend design.

### DSA

- Reviewed **Rotting Oranges**
- Reviewed **K Closest Points to Origin**
- Focused on mixed-pattern recognition, BFS state propagation, and heap-based selection

### Python

- Added concurrency design review
- Covered lock ownership, bounded worker pools, futures, and avoiding unbounded concurrency

### SQL

- Added queue/event persistence exercise
- Covered transactional outbox state, delivery records, retry scheduling, and `SKIP LOCKED`

### LeetCode

- Rotting Oranges
- K Closest Points to Origin

### Backend

- Added event-driven API patterns
- Covered durable event contracts, transaction boundaries, and outbox-oriented publication

### System Design

- Added Notification System HLD
- Covered asynchronous delivery, transactional outbox, queues, workers, idempotency,
  retries, backpressure, ordering, scaling, and failure modes

### Project

- Added `projects/notification-service/notification_system_design.md`
- Extended the existing Notification Service LLD into a distributed-system design
- Documented API contracts, state transitions, delivery semantics, reliability, and security

Day 67 connects the existing notification LLD to a production-oriented
distributed architecture where durable intent, asynchronous delivery, and
idempotent processing are explicit boundaries.

---

## Day 68 — System Design & LLD: Chat Application

Day 68 moves from the Notification System into a real-time Chat Application HLD
while continuing mixed interview practice and asynchronous backend design.

### DSA

- Reviewed **Longest Consecutive Sequence**
- Reviewed **Word Break**
- Focused on mixed-pattern recognition, hashing, dynamic programming, invariants,
  and complexity explanation

### Python

- Added async architecture review
- Covered bounded concurrency, timeouts, cancellation, task ownership, and backpressure

### SQL

- Added chat/message schema exercise
- Covered rooms, membership, durable messages, idempotency keys, read cursors,
  and cursor-based history pagination

### LeetCode

- Longest Consecutive Sequence
- Word Break

### Backend

- Added WebSocket concepts
- Covered connection lifecycle, room membership, broadcast, and failure isolation

### System Design

- Added Chat Application HLD
- Covered WebSocket gateways, durable persistence, cross-instance fan-out,
  ordering, reconnects, backpressure, capacity, security, and observability

### Project

- Added `projects/chat-application/README.md`
- Added `projects/chat-application/architecture.md`
- Documented the project architecture, core flows, implementation boundaries,
  and reliability checklist

Day 68 establishes the architectural boundary between durable chat state and
real-time connection state, preparing the roadmap for scalable real-time backend
design.

---

## Day 69 — System Design & LLD: News Feed

Day 69 moves from real-time Chat Application design into a read-heavy News Feed
HLD while continuing mixed interview practice and performance-oriented backend
design.

### DSA

- Reviewed **Find Median from Data Stream**
- Reviewed **Search in Rotated Sorted Array**
- Focused on mixed-pattern recognition, invariants, and complexity explanation

### Python

- Added performance and scalability review
- Covered measurement, workload classification, bounded batching, and scaling choices

### SQL

- Added feed/query design exercise
- Covered follow relationships, cursor pagination, feed indexes, and materialized feed entries

### LeetCode

- Find Median from Data Stream
- Search in Rotated Sorted Array

### Backend

- Added pagination and caching at scale
- Covered cursor pagination, bounded caching, TTLs, invalidation, and cache fallback

### System Design

- Added News Feed HLD
- Covered fan-out strategies, caching, pagination, asynchronous propagation,
  consistency, scaling, failure handling, and observability

### Project

- Added `projects/news-feed/README.md`
- Added `projects/news-feed/architecture.md`
- Documented hybrid feed generation, core flows, caching, pagination, and reliability

Day 69 establishes the key News Feed scaling trade-off: controlling fan-out cost
while keeping the read path fast, bounded, and resilient.

---

## Day 70 — System Design Review and Portfolio Pack

Day 70 closes the System Design & LLD phase with a timed review and a consolidated portfolio index.

### DSA, Python, and SQL

- Completed a mixed review and timed assessment across DSA, Python, and SQL.
- Recorded weak areas for targeted follow-up rather than relying on an overall score alone.

### LeetCode

- Completed a timed assessment and reviewed correctness, complexity, and time management.

### Backend

- Reviewed architecture boundaries, request flows, persistence, caching, asynchronous work, and failure behavior across the design milestones.

### System Design

- Reviewed HLD bottlenecks, capacity assumptions, architecture trade-offs, and CAP behavior during network partitions.
- Consolidated the URL Shortener, Rate Limiter, Notification System, Chat Application, and News Feed designs.
- Added `system-design/day-70-review.md` and `projects/system-design-portfolio/README.md`.

### Project

- Added a system-design portfolio pack linking the major HLD artifacts and providing a consistent interview review checklist.

Day 70 completes the System Design & LLD phase and transitions the roadmap to structured interview preparation on Day 71.

---

## Day 71 — Interview Preparation

Day 71 starts structured interview preparation across DSA, Python, SQL, backend
fundamentals, and system design.

- **DSA:** Review arrays, strings, and hash maps; practice four easy/medium
  problems using existing solutions such as `dsa/arrays/two_sum.py`,
  `dsa/arrays/contains_duplicate.py`, `dsa/arrays/valid_anagram.py`, and
  `dsa/hashing/group_anagrams.py`.
- **Python:** Added `python/interview_fundamentals.py` with runnable examples
  for common language concepts.
- **SQL:** Added `sql/interview_set_1.sql` for filtering, joins, grouping,
  HAVING, and subquery practice.
- **Backend:** Added `backend/http_rest_interview.md` for HTTP and REST
  interview review.
- **System Design:** Added `system-design/interview_framework.md` to structure
  requirements, estimation, API design, bottleneck analysis, and trade-offs.
- **Project:** Added `projects/task-manager/resume_bullets.md` with
  evidence-based resume bullet drafts for the Task Manager.

---

## Day 72 — Interview Preparation

Day 72 continues structured interview preparation with linked lists, stacks,
queues, object-oriented Python, SQL joins and grouping, backend frameworks, and
an end-to-end URL Shortener mock interview.

- **DSA:** Practiced four easy/medium problems by reusing existing solutions:
  `dsa/linked_list/reverse_linked_list.py`,
  `dsa/linked_list/linked_list_cycle.py`, `dsa/stack/valid_parentheses.py`,
  and `dsa/queue/implement_queue_using_stacks.py`.
- **Python:** Added `python/oop_interview_questions.md` for OOP concepts,
  principles, and practical design trade-offs.
- **SQL:** Added `sql/interview_set_2.sql` for join and grouping interview
  queries, including unmatched rows and aggregation filters.
- **Backend:** Added `backend/framework_interview.md` for Flask, Django/DRF,
  and FastAPI interview questions.
- **System Design:** Added `system-design/url-shortener-mock-interview.md` for a
  timed URL Shortener design walkthrough and follow-up questions.
- **Project:** Added `projects/url-shortener/resume_bullets.md` with
  implementation-verifiable resume bullet drafts.

The DSA review reuses existing implementations; no duplicate solution files
were added.

---

## Day 73 — Interview Preparation

Day 73 continues interview preparation with tree/BST problem solving, advanced
Python language features, SQL window functions and CTEs, authentication/JWT,
and a Rate Limiter mock interview.

- **DSA:** Practiced four medium problems by reusing existing implementations:
  `dsa/binary_tree/binary_tree_level_order_traversal.py`,
  `dsa/binary_tree/diameter_of_binary_tree.py`,
  `dsa/binary_search_tree/kth_smallest_element.py`, and
  `dsa/binary_search_tree/validate_binary_search_tree.py`.
- **Python:** Added `python/advanced_python_interview.md` for decorators,
  generators/iterators, and context managers.
- **SQL:** Added `sql/interview_set_3.sql` for ranking, running totals, CTEs,
  and filtering results using window-function patterns.
- **Backend:** Added `backend/authentication_jwt_interview.md` for token
  validation, lifecycle, authorization, and framework-specific questions.
- **System Design:** Added `system-design/rate-limiter-mock-interview.md` for
  algorithm selection, distributed enforcement, failure modes, and observability.
- **Project:** Added `projects/technical_skills_mapping.md` to map resume skills
  to verifiable repository evidence.

The DSA review reuses existing implementations; no duplicate solution files
were added.

---

## Day 74 — Interview Preparation

Day 74 continues interview preparation with heap/graph problem solving, Python concurrency, SQL indexing and optimization, backend testing/logging/security, caching and Redis design, and portfolio review.

- **DSA:** Reused four medium solutions: Kth Largest Element, Top K Frequent Elements, Network Delay Time, and Course Schedule II.
- **Python:** Added `python/asyncio_concurrency_interview.md` for AsyncIO and concurrency interview questions.
- **SQL:** Added `sql/interview_set_4.sql` for index design and query optimization practice.
- **Backend:** Added `backend/testing_logging_security_interview.md` for testing, observability, and security interview review.
- **System Design:** Added `system-design/caching-redis-mock-interview.md` for a caching/Redis mock interview.
- **Project:** Updated `projects/system-design-portfolio/README.md` with a portfolio-readiness checklist.

The DSA review reuses existing implementations; no duplicate solution files were added.

---

## Day 75 — Interview Preparation

Day 75 continues structured interview preparation with dynamic-programming patterns, Python memory and performance, SQL transactions and isolation, Docker and deployment, database-scaling design, and a production-readiness review.

- **DSA:** Practiced four medium DP problems by reusing existing solutions: Coin Change, Longest Increasing Subsequence, Word Break, and Target Sum.
- **Python:** Added `python/memory_performance_interview.md` for memory management, profiling, and performance interview questions.
- **SQL:** Added `sql/transactions_isolation_interview.md` for ACID, isolation levels, concurrency anomalies, locking, and deadlocks.
- **Backend:** Added `backend/docker_deployment_interview.md` for containerization, configuration, health checks, migrations, and deployment troubleshooting.
- **System Design:** Added `system-design/database-scaling-mock-interview.md` for database bottleneck analysis and scaling trade-offs.
- **Project:** Added `projects/production_readiness_checklist.md` to review application behavior, data integrity, security, deployment, observability, and portfolio evidence.

The DSA review reuses existing implementations; no duplicate solution files were added.

---

## Day 76 — Interview Preparation

Day 76 continues interview preparation with sliding-window/two-pointer problem solving, Python coding style and debugging, timed SQL practice, API design, Kafka/event-driven architecture, and an incident/debugging walkthrough.

- **DSA:** Reused existing solutions for Longest Substring Without Repeating Characters, Minimum Size Subarray Sum, Container With Most Water, and 3Sum; no duplicate solution files were added.
- **Python:** Added `python/coding_style_debugging_interview.md` for maintainable code, exception handling, code review, and systematic debugging.
- **SQL:** Added `sql/interview_set_5.sql` for eight timed PostgreSQL-oriented query and index-design exercises.
- **Backend:** Added `backend/api_design_interview.md` for REST contracts, validation, pagination, idempotency, compatibility, and observability.
- **System Design:** Added `system-design/kafka-event-driven-mock-interview.md` for event-driven design, Kafka delivery semantics, idempotency, and failure handling.
- **Project:** Added `projects/incident_debugging_walkthrough.md` as an incident investigation and prevention interview template.

The DSA review reuses existing implementations; no duplicate solution files were added.

---

## Day 77 — Interview Preparation

Day 77 focuses on binary-search and interval reasoning, Python concurrency coding, timed schema design, distributed-systems fundamentals, a chat-system design mock interview, and a clear architecture walkthrough for the portfolio.

- **DSA:** Reused existing binary-search and interval solutions for four medium problems; no duplicate LeetCode solution files were added.
- **Python:** Added `python/concurrency_coding_interview.md` with bounded async I/O, thread safety, CPU-bound work, event-loop blocking, and producer–consumer exercises.
- **SQL:** Added `sql/schema_design_timed_exercise.sql` with a PostgreSQL chat schema, constraints, indexes, idempotency, and keyset-pagination prompts.
- **Backend:** Added `backend/distributed_systems_interview.md` covering consistency, delivery semantics, retries, idempotency, outbox patterns, ordering, sagas, and troubleshooting.
- **System Design:** Added `system-design/chat-system-mock-interview.md` with requirements, APIs, architecture, message flow, scaling, reliability, and trade-offs.
- **Project:** Added `projects/architecture_explanation_practice.md` to rehearse the project's problem, architecture, data/API design, failure handling, trade-offs, and evidence.

The DSA review reuses existing implementations; no duplicate solution files were added.

---

## Day 78 — Interview Preparation

Day 78 combines backtracking and greedy problem solving with a practical Python service exercise, a mixed SQL interview set, a timed REST API build, a News Feed mock interview, and an end-to-end Task Manager coding exercise.

- **DSA:** Reused Combination Sum II, Palindrome Partitioning, Jump Game, and Gas Station; no duplicate solution files were added.
- **Python:** Added `python/practical_backend_coding_exercise.py` with validation, a repository protocol, bounded pagination, status updates, and smoke checks.
- **SQL:** Added `sql/interview_set_6.sql` with mixed PostgreSQL interview queries and concurrency/index discussion prompts.
- **Backend:** Added `backend/build_rest_api_timed_exercise.py` with Flask CRUD endpoints, validation, consistent errors, and bounded pagination.
- **System Design:** Added `system-design/news-feed-mock-interview.md` for a timed News Feed architecture discussion.
- **Project:** Added `projects/task-manager/day_78_end_to_end_exercise.md` with end-to-end requirements, API contract, implementation sequence, and test matrix.

The API and service exercises use in-memory storage for interview practice; they do not replace the project's existing persistence or authorization layers.

---

## Day 79 — Interview Preparation

- Mixed timed DSA, Python, and SQL assessments.
- Five mixed LeetCode problems with time and complexity review.
- Backend debugging exercise with validation and smoke tests.
- Full system design mock interview for a news feed service.
- Portfolio weak-area identification and repair checklist.

---

## Day 80 — Interview Preparation

Day 80 focuses on evidence-based weak-area repair after the Day 79 assessments and finalization of the primary portfolio project.

- **DSA:** Added `dsa/weak_area_repair.py` with focused hash-map, binary-search, and interval implementations plus smoke tests.
- **Python:** Added `python/weak_area_repair.py` for generator-based batching, input validation, and bounded transient retries.
- **SQL:** Added `sql/weak_area_repair.sql` with customer revenue, per-customer ranking, product aggregation, and query-plan review.
- **LeetCode:** Added `leetcode/day80_timed_assessment.md` for a five-problem, 75-minute targeted assessment using existing solutions.
- **Backend:** Added `backend/weak_area_repair.py` for service validation, status updates, predictable errors, and regression checks.
- **System Design:** Added `system-design/weak-area-repair.md` to diagnose and repair one gap from the Day 79 mock interview.
- **Project:** Added `projects/day80_finalize_primary_project.md` to verify documentation, tests, setup, demo readiness, and honest project claims.

The repair exercises are intentionally focused. Choose the weakest area using assessment evidence, rerun the relevant checks, and document the remaining limitations.

---

## Day 81 — Final Integration

Day 81 begins the final integration phase by connecting interview fundamentals with a coherent capstone architecture.

- **DSA:** Added `dsa/full_interview_set.py` with hash-map, binary-search, interval-merging, and BFS shortest-path exercises plus smoke tests.
- **Python:** Added `python/backend_python_review.py` for validated pagination, batching, and bounded transient retries.
- **SQL:** Added `sql/full_interview_set.sql` with joins, aggregation, window functions, CTEs, and query-plan review prompts.
- **LeetCode:** Added `leetcode/day81_full_interview_set.md` for five mixed problems across arrays, binary search, intervals, and graphs.
- **Backend:** Added `backend/api_architecture_review.py` for endpoint validation and consistent success/error response envelopes.
- **System Design:** Added `system-design/end_to_end_design_exercise.md` for an end-to-end task-management API design.
- **Project:** Added `projects/day81_capstone_requirements_architecture.md` to define capstone requirements, contracts, architecture, risks, and acceptance criteria.

The capstone document is a planning artifact. Replace its generic examples with the selected project's real requirements and distinguish implemented behavior from future plans.

---

## Day 82 — Final Integration

Day 82 continues capstone integration by reviewing DP/backtracking, asynchronous
concurrency, transaction safety, authentication/security, scalability, and
database/API contracts.

- **DSA:** Added `dsa/day82_dp_backtracking_review.py` with smoke-tested obstacle-grid DP, Combination Sum, and Word Search exercises.
- **Python:** Added `python/async_concurrency_review.py` for bounded AsyncIO concurrency and order-preserving results.
- **SQL:** Added `sql/transactions_optimization_review.sql` for transaction boundaries, conditional writes, idempotency, and query-plan review.
- **LeetCode:** Added `leetcode/day82_mixed_interview_set.md` for five mixed DP/backtracking/interview problems.
- **Backend:** Added `backend/auth_security_review.py` for authentication, ownership/role checks, and bounded pagination.
- **System Design:** Added `system-design/scalability_review.md` for workload sizing, bottleneck analysis, and scaling trade-offs.
- **Project:** Updated `projects/day81_capstone_requirements_architecture.md` with database integrity and API contract details.

The examples are interview exercises and planning aids. Validate schema assumptions, test the real application, and distinguish measured results from illustrative targets.

---

## Day 83 — Final Integration

Day 83 reviews tree/graph patterns, Python testing and observability, SQL indexing/schema decisions, backend testing/logging/metrics, and service reliability while beginning capstone implementation sprint 1.

- **DSA:** Added `dsa/day83_trees_graphs_review.py` with binary-tree BFS/BST validation, graph connected-components traversal, and topological-sort cycle detection.
- **Python:** Added `python/day83_testing_observability_review.py` for exception-safe operation instrumentation, structured logs, and in-process metrics.
- **SQL:** Added `sql/day83_indexing_schema_review.sql` for composite/partial indexes, integrity constraints, and execution-plan review.
- **LeetCode:** Added `leetcode/day83_mixed_interview_set.md` with five mixed tree, graph, and hashing problems.
- **Backend:** Added `backend/day83_testing_logging_metrics_review.py` for testing and request-observability patterns.
- **System Design:** Added `system-design/day83_reliability_review.md` covering SLOs, dependency failures, resilience patterns, and observability.
- **Project:** Added `projects/day83_capstone_implementation_sprint1.md` and `projects/task-manager/task_service.py` to begin a testable service boundary without replacing existing application files.

The capstone service currently uses in-memory storage as a development artifact. It is not a substitute for the project's database-backed repository, and production readiness should only be claimed after integration and tests.

---

## Day 84 — Final Integration

Day 84 reviews arrays, hashing, and sliding-window patterns alongside Python packaging, production database practices, Docker/CI/CD deployment, and deployment operations while continuing capstone implementation sprint 2.

- **DSA:** Added `dsa/day84_arrays_hashing_sliding_window_review.py` with smoke-tested array, hashing, and sliding-window exercises.
- **Python:** Added `python/day84_packaging_deployment_review.py` for required configuration validation, runtime checks, and project-root discovery.
- **SQL:** Added `sql/day84_production_database_review.sql` for production connection, schema, transaction, and backup/restore review.
- **LeetCode:** Added `leetcode/day84_mixed_interview_set.md` with five arrays, hashing, and sliding-window problems.
- **Backend:** Added `backend/day84_docker_cicd_deployment_review.py` for deployment configuration and release-gate exercises.
- **System Design:** Added `system-design/day84_deployment_operations_review.md` covering CI/CD, rollout strategies, operational readiness, and rollback.
- **Project:** Added `projects/day84_capstone_implementation_sprint2.md` for packaging, deployment, CI gates, database safety, and operational acceptance criteria.

These artifacts are review exercises and planning aids. Confirm actual application configuration, CI behavior, database schema, and deployment environment before treating any checklist item as implemented.

---

## Day 85 — Final Integration

Day 85 focuses on binary search, intervals, and greedy patterns, Python performance, practical SQL query optimization, backend caching, and measured bottleneck analysis for the capstone.

- **DSA:** Added `dsa/day85_binary_search_intervals_greedy_review.py` with lower-bound search, interval merging, and greedy reachability smoke tests.
- **Python:** Added `python/day85_performance_review.py` for basic timing and bounded-memory chunk processing.
- **SQL:** Added `sql/day85_query_optimization_practical.sql` for execution-plan comparison, composite indexing, keyset pagination, and index-usage review.
- **LeetCode:** Added `leetcode/day85_mixed_interview_set.md` with five binary-search, interval, and greedy interview problems.
- **Backend:** Added `backend/day85_performance_caching_review.py` with a testable TTL cache and cache-aside behavior.
- **System Design:** Added `system-design/day85_bottleneck_analysis.md` for measurement-led performance investigation and caching trade-offs.
- **Project:** Added `projects/day85_capstone_redis_caching_performance.md` for a measured Redis/query optimization sprint and acceptance criteria.

These are review exercises and implementation guidance. Validate query plans against representative data and integrate Redis into the real capstone only when tests and measurements support the change.

---

## Day 86 — Security and Error Handling

- **DSA:** Added `dsa/day86_mixed_hard_pattern_review.py` with smoke-tested monotonic-stack, sliding-window, and Dijkstra examples.
- **Python:** Added `python/day86_security_review.py` for constant-time token comparison, secure token generation, path-containment checks, and integrity fingerprints.
- **SQL:** Added `sql/day86_security_integrity_review.sql` for least-privilege review, integrity constraints, parameterization, and row-level security inspection.
- **LeetCode:** Added `leetcode/day86_security_and_mixed_review.md` with a four-medium/one-hard practice workflow and security reasoning prompts.
- **Backend:** Added `backend/day86_security_hardening_review.py` for production configuration checks, resource ownership, and sanitized error payloads.
- **System Design:** Added `system-design/day86_security_failure_modes.md` covering threat modeling and explicit dependency/abuse failure behavior.
- **Project:** Added `projects/day86_capstone_security_error_handling.md` for capstone authorization, validation, error contracts, and security acceptance criteria.

These are review exercises and implementation guidance. Adapt security controls to the real framework, threat model, and deployment environment; verify them with integration tests before claiming production readiness.

---

## Day 87 — Final Integration

Day 87 is a full timed assessment across DSA, Python, SQL, LeetCode, backend engineering, and system design, with a capstone sprint focused on tests and observability.

- **DSA:** Added `dsa/day87_full_timed_assessment.py` with hashing, sliding-window, tree BFS, topological-sort, and dynamic-programming exercises.
- **Python:** Added `python/day87_full_timed_assessment.py` covering chunked iteration, selective retries, context managers, and timing.
- **SQL:** Added `sql/day87_full_timed_assessment.sql` with joins, window functions, aggregation, and query-plan review.
- **LeetCode:** Added `leetcode/day87_interview_simulation.md` with a timed interview protocol and scorecard.
- **Backend:** Added `backend/day87_full_backend_interview_simulation.py` for pagination validation, stable error contracts, and resource ownership.
- **System Design:** Added `system-design/day87_full_system_design_simulation.md` for an end-to-end Task Manager API design interview.
- **Project:** Added `projects/day87_capstone_tests_observability.md` for capstone test coverage, safe instrumentation, and acceptance criteria.

Treat these as timed practice and implementation guidance. Run the repository's full test suite and document any integration gaps before making production-readiness claims.

---

## Day 88 — Targeted Weak-Area Repair

Day 88 repairs the weak areas identified during the Day 87 full assessment and documents the capstone architecture. Select work from actual assessment results rather than treating every practice item as a confirmed weakness.

- **DSA:** Added `dsa/day88_weak_area_repair.py` with hashing, sliding-window, tree BFS, topological-sort, and dynamic-programming repair exercises.
- **Python:** Added `python/day88_weak_area_repair.py` for chunked iteration, selective retries, pagination validation, and monotonic timing.
- **SQL:** Added `sql/day88_weak_area_repair.sql` for join/filter placement, window functions, aggregation, and measured query-plan review.
- **LeetCode:** Added `leetcode/day88_targeted_repair_set.md` with a targeted re-solve protocol and repair log.
- **Backend:** Added `backend/day88_weak_area_repair.py` for pagination contracts, sanitized API errors, and resource ownership checks.
- **System Design:** Added `system-design/day88_weak_area_repair.md` with a failure-mode drill and architecture review checklist.
- **Project:** Added `projects/day88_capstone_documentation_architecture.md` for portfolio documentation, an architecture diagram, and demo acceptance criteria.

These files are repair exercises and documentation templates. Verify all examples against the real capstone before claiming deployment or production readiness.

---

## Day 89 — Final Mixed Assessment and Portfolio Polish

- **DSA:** Added `dsa/day89_final_mixed_assessment.py` for a final mixed set covering hashing, sliding windows, tree BFS, topological sorting, and dynamic programming.
- **Python:** Added `python/day89_final_interview_review.py` for generators, retry boundaries, pagination, dataclasses, and timing.
- **SQL:** Added `sql/day89_final_interview_review.sql` for joins, window functions, transactions, and query-plan review.
- **LeetCode:** Added `leetcode/day89_final_timed_set.md` with a timed five-problem set and scorecard.
- **Backend:** Added `backend/day89_final_interview_review.py` for pagination, API error contracts, ownership, and idempotency-key validation.
- **System Design:** Added `system-design/day89_final_mock_interview.md` with a structured mock interview, architecture sketch, and self-review scorecard.
- **Project:** Added `projects/day89_capstone_final_polish_demo_checklist.md` for final README polish, reproducible validation, and a short demo plan.

Run the code examples and project checks in the target environment before recording results or describing the capstone as production-ready.

---

## Day 90 — Final Assessment and Portfolio Readiness

Day 90 closes the roadmap with final benchmarks, long-term practice plans, and a portfolio readiness review. Use actual assessment results to choose the next learning priorities.

- **DSA:** Added `dsa/day90_final_assessment_long_term_plan.py` for a final mixed benchmark across hashing, sliding windows, trees, graphs, and dynamic programming.
- **Python:** Added `python/day90_final_assessment_long_term_plan.py` covering typed assessment records, generators, selective retries, and timing.
- **SQL:** Added `sql/day90_final_assessment_long_term_plan.sql` for joins, window functions, transaction review, and measured query-plan analysis.
- **LeetCode:** Added `leetcode/day90_final_benchmark_set.md` with a timed benchmark, scorecard, and spaced-repetition plan.
- **Backend:** Added `backend/day90_backend_engineer_checklist.py` for API contracts, pagination, resource ownership, and idempotency checks.
- **System Design:** Added `system-design/day90_hld_lld_checklist.md` for final HLD/LLD review, trade-offs, and ongoing practice.
- **GenAI:** Added `genai/day90_langchain_rag_agents_mcp_checklist.md` covering LangChain, RAG, agents, MCP, evaluation, and trust boundaries.
- **Project:** Added `projects/day90_capstone_portfolio_readiness.md` for final validation, documentation, demo, and portfolio readiness.

Run the examples and project checks in the target environment before recording results or claiming production readiness. The long-term plan should be driven by demonstrated gaps and verified project evidence.


---

## Day 90 Completion — What the Status Means

The 90-day learning sequence and its review/assessment artifacts are present in
this repository. The topic checkmarks above mean that the topic has learning
material or a practical exercise in the repository; they do **not** mean that
every technology has been deployed as a production service.

Phase 1 learning artifacts and the 90-day sequence are present and navigable.
The eight Phase 2 projects now have project-local READMEs, dependency manifests,
setup instructions, tests, demo paths, architecture decisions, and limitation
notes. An earlier attempt to run a clean-clone acceptance could not resolve
GitHub or the Python package index, so that specific step was left open at Day 90.
It was completed on 2026-12-07 in hosted CI: the full clean-clone install and
236-project-test suite ran green on Python 3.12 and 3.14 (`fcc2339`), with live
Redis and live PostgreSQL integration checks added on top of the local Python 3.14
suites. See [projects/PORTFOLIO_RELEASE.md](projects/PORTFOLIO_RELEASE.md) for
the exact evidence and the current release decision: **READY**, tagged
`v1.0-portfolio` (this supersedes the Day 7 "NOT READY" decision). Topic
checkmarks represent learning artifacts, not production deployments.
