# Python

This directory contains Python concepts and implementations covered throughout the Backend Engineer Roadmap.

The focus is on building strong Python fundamentals for backend development, followed by advanced topics related to concurrency and asynchronous programming.

---

## Topics

### Iterables & Iterators

- Iterables
- Iterators
- `iter()`
- `next()`

### enumerate()

Using `enumerate()` to iterate over collections while tracking indexes.

### zip()

Combining multiple iterables into pairs or groups of related values.

### List Comprehensions

Concise syntax for creating lists from iterable data.

### Dictionary Comprehensions

Concise syntax for creating dictionaries from iterable data.

### Functions

- Function definitions
- Parameters
- Return values
- Default arguments
- Keyword arguments

### *args & **kwargs

Handling variable numbers of positional and keyword arguments.

### Variable Scope

Understanding Python's LEGB scope resolution:

- Local
- Enclosing
- Global
- Built-in

### Lambda Functions

Small anonymous functions commonly used with functional programming patterns.

### First-Class Functions

Functions as first-class objects that can be:

- Assigned to variables
- Passed as arguments
- Returned from other functions

### Higher-Order Functions

Functions that accept other functions as arguments or return functions.

### Nested Functions

Functions defined inside other functions.

### Closures

Functions that retain access to variables from their enclosing scope.

### Decorators

Functions that modify or extend the behavior of other functions.

### Generators

Lazy iteration using:

- `yield`
- Generator functions
- Generator expressions

### Exception Handling

Handling runtime errors using:

- `try`
- `except`
- `else`
- `finally`
- `raise`

### Context Managers

Managing resources safely using:

- `with`
- `__enter__`
- `__exit__`
- `contextlib`

### Threading

Running multiple threads within a process.

Topics include:

- `threading.Thread`
- Thread creation
- Starting threads
- Joining threads
- Shared state
- Race conditions
- Locks

### Multiprocessing

Running work across multiple processes.

Topics include:

- `multiprocessing.Process`
- Process creation
- Starting processes
- Joining processes
- Process isolation
- CPU-bound workloads

---

### AsyncIO vs Threading vs Multiprocessing

Python supports different concurrency models, and each is best suited to different kinds of workloads.

- Threading is often used for I/O-bound tasks.
- Multiprocessing is better for CPU-bound operations.
- AsyncIO is efficient for many concurrent I/O operations with a single event loop.

File: `asyncio_vs_threading_vs_multiprocessing.py`

---

### Type Hints

Type hints make Python code more explicit, easier to read, and better supported by IDE tooling and static analysis.

Topics include:

- Function annotations
- Built-in generics like `list[int]` and `dict[str, int]`
- `Optional[T]`
- Return type annotations
- Improved maintainability and editor help

File: `type_hints.py`

Type hints are especially useful in backend services when modeling inputs, outputs, and domain data.

---

## Dataclasses

Day 15 introduces dataclasses for defining simple classes with less boilerplate.

Dataclasses automatically generate common methods like `__init__`, `__repr__`, and `__eq__`.

Topics include:

- `@dataclass` decorator
- Field definitions
- Automatic method generation (`__init__`, `__repr__`, `__eq__`)
- Field defaults and `field(default_factory=...)`
- Post-initialization with `__post_init__`
- Immutable dataclasses with `frozen=True`
- Comparison methods with `order=True`
- Type hints integration

File: `dataclasses.py`

Dataclasses are particularly useful for:

- Defining data structures
- Request/response models in APIs
- Configuration objects
- Domain models in backend services
- Reducing boilerplate code while maintaining readability

---

## Day 19 — OOP Design

Day 19 reviews object-oriented design with a backend-engineering focus.

Topics include:

- Composition vs inheritance
- Encapsulation
- Abstraction
- Polymorphism
- Single Responsibility Principle
- Open/Closed Principle
- Liskov Substitution Principle
- Interface Segregation Principle
- Dependency Inversion Principle
- Dependency injection

File:

`oop_design.py`

The examples emphasize composition and dependency inversion because
these patterns make backend components easier to test, replace, and extend.

---

# AsyncIO

AsyncIO provides asynchronous programming capabilities for handling I/O-bound operations efficiently.

Day 11 introduced the fundamentals of asynchronous programming.

Day 12 builds on those fundamentals by working with asyncio tasks, concurrency, timeouts, and cancellation.

---

## AsyncIO Fundamentals

Topics covered:

- Event loop
- Coroutines
- `async`
- `await`
- I/O-bound asynchronous execution
- `asyncio.run()`
- `asyncio.sleep()`

File:

`asyncio_basics.py`

---

## AsyncIO Tasks

Topics covered:

- `asyncio.create_task()`
- `asyncio.gather()`
- Running multiple coroutines concurrently
- Timeouts
- `asyncio.wait_for()`
- `asyncio.TimeoutError`
- Task cancellation
- `asyncio.CancelledError`

File:

`asyncio_tasks.py`

---

## Sequential vs Concurrent Async Execution

Sequential execution waits for each coroutine to finish before starting the next operation.

Concurrent execution schedules multiple coroutines so they can make progress while other coroutines are waiting for I/O.

Example:

```text
Sequential:

Task 1
   ↓
Wait
   ↓
Task 2
   ↓
Wait
   ↓
Complete

Concurrent:

Task 1 ──────────────┐
                     ├── Complete
Task 2 ────────┐     │
               └─────┘
```

---

## asyncio.create_task()

`asyncio.create_task()` schedules a coroutine to run as an asyncio Task.

Example:

```python
task = asyncio.create_task(fetch_data())
```

The task can then be awaited later.

This is useful when multiple asynchronous operations should be scheduled before waiting for their results.

---

## asyncio.gather()

`asyncio.gather()` waits for multiple awaitable objects and returns their results.

Example:

```python
results = await asyncio.gather(
    task_1,
    task_2,
)
```

The returned results preserve the order of the awaitables passed to `gather()`.

---

## Timeouts

Long-running asynchronous operations can be limited using:

`asyncio.wait_for()`

Example:

```python
result = await asyncio.wait_for(
    fetch_data(),
    timeout=2,
)
```

If the operation exceeds the timeout, `asyncio.TimeoutError` is raised.

Timeouts are useful for preventing an application from waiting indefinitely for an external service.

---

## Task Cancellation

An asyncio task can be cancelled using:

```python
task.cancel()
```

The coroutine can respond to cancellation through `asyncio.CancelledError`.

Cancellation is useful when:

- A timeout occurs
- A request is disconnected
- A task is no longer required
- An application is shutting down

---

# AsyncIO vs Threading vs Multiprocessing

| Feature | AsyncIO | Threading | Multiprocessing |
| --- | --- | --- | --- |
| Execution model | Cooperative | Concurrent threads | Separate processes |
| Best suited for | I/O-bound work | I/O-bound work | CPU-bound work |
| Memory | Shared process | Shared process | Separate processes |
| Context switching | Cooperative | OS-managed | OS-managed |
| CPU parallelism | No | Limited by GIL for Python code | Yes |
| Typical use | Network I/O | Blocking I/O | CPU-heavy workloads |

---

## Python Memory Model

Day 16 covers how Python variables reference objects in memory.

Topics include:

- Object references
- Assignment and aliasing
- Mutability
- Identity vs equality
- `is` vs `==`
- Shallow copy
- Deep copy
- `copy.copy()`
- `copy.deepcopy()`

**File:** `memory_model.py`

---

## Iterators and Generators

- Iterator patterns
- Generator patterns
- Lazy evaluation
- Generator pipelines

**File:** `iterator_generator_patterns.py`

---

### Day 18 — Context Managers + Decorators Revision

Day 18 revisits Context Managers and Decorators with emphasis on
their practical use in backend applications.

Context managers provide reliable setup and cleanup around resources.

Decorators allow cross-cutting behavior such as:

- Logging
- Authorization
- Validation
- Timing
- Error handling

The Task Manager project applies these concepts alongside generator
pipelines and standardized error handling.

---

Understanding references and mutability is important when working with:

- Lists
- Dictionaries
- Nested objects
- Function arguments
- Shared state
- API data structures

---

# Day 22 — AsyncIO HTTP and Database Workloads

Day 22 applies AsyncIO to backend-style I/O workloads.

Topics include:

- Async HTTP operations
- Async database operations
- Concurrent independent I/O
- `asyncio.create_task()`
- `asyncio.gather()`
- Avoiding blocking synchronous work in async handlers
- Choosing async-compatible clients and drivers

File:

`asyncio_http_database.py`

A common backend pattern is:

```text
Request
   |
   +----> Async HTTP call
   |
   +----> Async database query
   |
   v
Combine results
   |
   v
Response
```

The important distinction is that AsyncIO improves concurrency for operations
that spend time waiting on I/O. It does not make CPU-bound Python code
automatically execute in parallel.

---

# Learning Approach

For Python topics:

1. Understand the underlying language feature.
2. Implement a small example.
3. Understand common use cases.
4. Analyze trade-offs.
5. Apply the concept to backend development.
6. Practice with realistic examples.
7. Review how the concept interacts with other Python features.

The goal is to build Python knowledge that can be directly applied to production backend systems.

---

# Day 23 — Packaging, Virtual Environments & Dependency Management

Day 23 introduces the practical Python packaging workflow used to keep
backend projects isolated and reproducible.

Topics include:

- Virtual environments with `venv`
- Dependency installation with `pip`
- Dependency snapshots with `requirements.txt`
- Modern packaging configuration with `pyproject.toml`
- Dependency isolation and reproducibility
- Keeping development and runtime environments predictable

File:

`packaging_basics.py`

Day 23 also includes a small dependency example:

`requirements.txt`

A typical workflow is:

```text
Create .venv
    |
    v
Activate environment
    |
    v
Install dependencies
    |
    v
Record dependency versions
    |
    v
Recreate environment elsewhere
```

The important goal is that the application should not depend on whatever
packages happen to be installed globally on the developer's machine.

---

## Day 24 — Configuration Management

Day 24 introduces configuration management for backend services.

Topics include:

- Environment variables
- Environment-specific configuration
- Required settings
- Secret handling
- Avoiding hard-coded credentials
- Configuration validation at application startup

File:

`configuration_management.py`

The example keeps secrets outside source code and raises a clear configuration
error when a required secret is missing.

## Day 25 — Debugging & Profiling Basics

Day 25 focuses on a practical debugging workflow for backend Python code.

Topics include:

- Reading tracebacks from the bottom up
- Identifying the exception type and failing line
- Reproducing failures with small inputs
- Using `timeit` for focused timing measurements
- Using `cProfile` and `pstats` to locate expensive functions
- Measuring before optimizing

File:

`debugging_and_profiling.py`

The goal is to separate correctness debugging from performance profiling and
to use measurements rather than assumptions when investigating slow code.

---

## Day 26 — Performance Profiling

Day 26 focuses on measuring Python performance before making optimization
decisions.

Topics include:

- Performance profiling
- `timeit` for focused timing
- `cProfile` for function-level profiling
- `pstats` for reading profiler output
- Measuring representative workloads
- Avoiding premature optimization

File:

`debugging_and_profiling.py`

The profiling workflow complements Day 25 debugging work: first establish
correctness, then measure the actual performance bottleneck.

---

## Day 27 — FastAPI Typing & Pydantic Models

Day 27 connects Python type hints with FastAPI request and response contracts.

Topics include:

- Type annotations in FastAPI endpoints
- `Annotated`
- Pydantic `BaseModel`
- `Field` constraints
- Typed request bodies
- Typed response models
- Query-parameter validation

File:

`fastapi_typing_pydantic.py`

The goal is to make API contracts explicit so invalid input is rejected before
business logic runs and generated API documentation reflects the declared
schema.

---

## Day 28 — Async FastAPI

Day 28 connects Python `async`/`await` and concurrency concepts to FastAPI
request handling.

Topics include:

- `async def` FastAPI endpoints
- Awaiting I/O-bound operations
- `asyncio.gather()` for independent work
- Avoiding blocking operations in the async request path
- When synchronous endpoints are still appropriate

File:

`async_fastapi.py`

The example uses simulated I/O so the async control flow can be studied
without requiring an external service.

---

## Day 29 — Testing Async Code, Mocks & Dependency Overrides

Day 29 focuses on testing asynchronous Python code and isolating dependencies
during backend tests.

Topics include:

- Async test execution
- `AsyncMock`
- Await assertions
- Mocking asynchronous I/O
- Deterministic dependency behavior
- FastAPI dependency overrides

File:

`async_testing.py`

The example uses `AsyncMock` to test an async dependency without performing
real network I/O.

---

## Day 30 — Python Review

Day 30 consolidates the Python concepts introduced during the Backend
Engineering phase.

Review areas:

- AsyncIO and asynchronous execution
- Async FastAPI endpoint patterns
- Type hints and Pydantic-oriented typing
- Packaging and virtual environments
- Dependency management
- Async testing
- Mocks and dependency overrides
- Testing boundaries and reusable fixtures

The review emphasizes choosing the appropriate Python feature for backend
code rather than treating asynchronous execution, typing, packaging, or
testing patterns as isolated topics.

---

## Day 31 — Concurrency Review

Day 31 reviews thread safety and shared-state coordination.

Topics include:

- Race conditions
- Shared mutable state
- `threading.Lock`
- `threading.RLock`
- `threading.Condition`
- Critical sections
- Coordination between producer and consumer threads

File:

`concurrency_review.py`

The examples emphasize identifying the smallest critical section that must be
protected and using condition variables for coordination rather than relying
on timing assumptions.

---

## Day 32 — Thread Safety

Day 32 focuses on safe shared-state access across Python threads.

Topics include:

- Thread-safe shared state
- `threading.Lock`
- `threading.RLock`
- `threading.Condition`
- Critical-section boundaries
- Producer/consumer coordination
- Waiting with a condition instead of timing assumptions

File:

`thread_safety.py`

The examples complement the Day 31 concurrency review by isolating the
synchronization primitives used to protect and coordinate threaded work.

---

## Day 33 — Multiprocessing Pools, Queues & Process Boundaries

Day 33 focuses on using multiple processes for independent work and on
understanding how data crosses a process boundary.

Topics include:

- `multiprocessing.Pool`
- Pool-based task distribution
- `multiprocessing.Queue`
- Producer/consumer communication
- Process lifecycle and `join()`
- Serialization when data crosses process boundaries
- Choosing processes for CPU-bound work

File:

`multiprocessing_pools.py`

The example separates independent CPU-bound work from explicit inter-process
communication and keeps process creation behind the `__main__` guard.

---

## Day 34 — AsyncIO Queues

Day 34 focuses on using `asyncio.Queue` to coordinate asynchronous producers
and consumers.

Topics include:

- `asyncio.Queue`
- Async producer/consumer coordination
- Bounded queues and backpressure
- `await queue.put()` and `await queue.get()`
- `queue.join()` and `task_done()`
- Sentinel-based worker shutdown
- Keeping blocking work out of the event loop

File:

`async_queues.py`

The example uses a bounded queue and a sentinel value to demonstrate controlled
work submission and clean consumer shutdown.

---

## Day 35 — Concurrency Pitfalls & Testing

Day 35 focuses on the failure modes that make concurrent code difficult to
reason about and on deterministic testing techniques.

Topics include:

- Shared mutable state
- Synchronization boundaries
- Race-condition risks
- Avoiding timing-based test assertions
- `threading.Event` for coordination
- `unittest.mock.Mock` for collaborator verification
- Joining worker threads during test cleanup

File:

`concurrency_pitfalls.py`

The example emphasizes synchronization and explicit completion signals instead
of relying on `sleep()` to make concurrent tests pass.

---

## Day 36 — Serialization

Day 36 focuses on serialization formats and the security implications of
Python-specific object serialization.

Topics include:

- JSON serialization and deserialization
- Explicit schema mapping
- `json.dumps()` and `json.loads()`
- Pickle serialization concepts
- Python-specific object persistence
- Risks of untrusted pickle data

File:

`serialization.py`

JSON is preferred for interoperable application data. Pickle is suitable only
for trusted Python-to-Python data because unpickling untrusted input can execute
arbitrary code.

---

## Day 37 — Distributed Logging

Day 37 focuses on logging practices for distributed Python applications.

Topics include:

- JSON log formatting
- Correlation IDs
- `ContextVar` request context
- Consistent event fields
- Exception context
- Avoiding secrets and large payloads in logs

File:

`distributed_logging.py`

The example shows how one correlation ID can follow a request through multiple
log events while keeping the implementation on the Python standard library.

---

## Day 38 — Error Taxonomy & Custom Exceptions

Day 38 focuses on explicit exception taxonomies for backend services.

Topics include:

- Application/service exceptions
- Validation errors
- Not-found errors
- Conflict errors
- Dependency failures
- Retryable vs non-retryable errors
- Safe error payloads

File:

`custom_exceptions.py`

The example separates domain/client failures from transient dependency failures
so the service boundary can make consistent handling and retry decisions.

---

## Day 39 — Clean Architecture Boundaries

Day 39 focuses on keeping Python application rules independent from framework
and persistence details.

Topics include:

- Domain entities
- Application use cases
- Infrastructure adapters
- Dependency inversion
- Protocol-based ports
- Dependency injection
- Direction of dependencies

File:

`clean_architecture.py`

The example uses a small Expense entity and an injected store interface to show
how application logic can remain independent of a concrete storage adapter.

---

## Day 40 — Monthly Review + Timed Assessment

Day 40 consolidates the Python concepts covered during the first month of the
roadmap, with emphasis on backend-oriented usage and production reasoning.

Review areas:

- Core Python and data-model fundamentals
- Functions, closures, decorators, and generators
- Iterators and context managers
- Exception handling and custom exceptions
- Type hints and serialization
- AsyncIO, threading, and multiprocessing
- Concurrency pitfalls and testing
- Clean architecture, dependency injection, and maintainability

The timed assessment is intended to reveal weak areas before the roadmap moves
into Production Engineering on Day 41.

---

## Day 41 — Dockerizing Python Applications

Day 41 introduces the application-level considerations involved in packaging a
Python backend into a Docker image.

Topics include:

- Python runtime images
- Dependency installation inside an image
- Working directories
- Environment variables and runtime defaults
- Container startup commands
- Standard output/error logging
- Keeping application containers replaceable

The Task Manager Dockerfile in `projects/task-manager/Dockerfile` provides the
practical Dockerization example for the roadmap.

---

## Day 42 — Docker Compose & Service Dependencies

Day 42 extends Python containerization into a multi-container local
environment.

Topics include:

- Docker Compose service definitions
- Environment variables for service configuration
- Container-to-container networking
- Database and Redis service dependencies
- Health checks
- Reproducible local development environments
- Separating application configuration from container infrastructure

The repository root `docker-compose.yml` provides the practical Compose
configuration.

---

## Day 43 — Production Engineering

Day 43 focuses on separating runtime configuration from application code.

Topics include:

- Environment variables
- Configuration defaults
- Immutable settings
- Environment-specific runtime values
- Keeping deployment configuration outside source code

File:

`environment_config.py`

---

## Day 44 — Packaging & Reproducible Builds

Day 44 focuses on making Python builds repeatable across development and CI
environments.

Topics include:

- `pyproject.toml` as modern project metadata
- Dependency pinning and constraints
- Isolated build environments
- Wheel and source-distribution artifacts
- Clean-environment verification
- Testing the built artifact before release

File:

`packaging_reproducible_builds.py`

---

## Day 45 — Application Configuration for Deployment

Day 45 focuses on keeping deployment-specific runtime configuration outside
application source code.

Topics include:

- Environment-driven configuration
- Immutable runtime settings with `dataclass`
- Boolean and integer environment parsing
- Production safeguards such as disabling debug mode
- Database and Redis connection URLs
- Separating development and production values

File:

`application_configuration_for_deployment.py`

---

## Day 46 — Production Logging and Metrics

Day 46 focuses on production-friendly observability primitives in Python.

Topics include:

- Structured JSON logging
- Request-level context fields
- Request latency measurement
- Error counters and status-code counts
- Snapshotting in-process metrics for later export
- Keeping logs useful without recording sensitive request data

File:

`production_logging_metrics.py`

---

## Day 47 — Security Fundamentals

Day 47 introduces security practices for Python services.

Topics include:

- Cryptographically secure token generation with `secrets`
- One-way hashing for non-secret identifiers
- Constant-time comparison with `hmac.compare_digest`
- Requiring deployment secrets instead of silently relying on defaults
- Keeping secrets out of source code, logs, and error responses

File:

`security_fundamentals.py`

---

## Day 48 — Dependency and Vulnerability Management

Day 48 focuses on making Python dependency usage reproducible and auditable.

Topics include:

- Exact dependency version pinning with `==`
- Deterministic installation from `python-fundamentals/requirements.txt`
- Detecting unpinned requirements
- Running `pip-audit` against the pinned dependency set
- Reviewing dependency updates as security-sensitive changes
- Keeping application and CI dependency changes explicit

Files:

- `dependency_management.py`
- `requirements.txt`

The CI workflow now scans the pinned requirement set with `pip-audit`.

---

## Day 49 — Production Debugging

Day 49 focuses on debugging backend failures in a production context.

Topics include:

- Capturing symptoms and hypotheses
- Recording evidence
- Measuring operation latency
- Logging internal exceptions
- Producing safe exception summaries
- Capturing tracebacks for internal diagnostics

File:

`production_debugging.py`

The workflow separates evidence collection from mitigation so production
debugging remains systematic and auditable.

---

## Day 50 — Review + Weak-Area Repair

Day 50 consolidates the Python concepts covered during Production Engineering.

Review areas:

- Production debugging
- Logging and metrics
- Security fundamentals
- Dependency and vulnerability management
- Application configuration
- Packaging and reproducible builds
- AsyncIO, concurrency, and exception handling
- Testing and maintainable backend code

The session is focused on repairing weak areas rather than introducing a new
major Python topic. Existing examples are used to revisit concepts that need
additional practice before moving into GenAI Engineering.

---

## Day 51 — Async + API Integration Review

Day 51 reviews asynchronous API integration patterns that are useful when a
backend calls external AI or service APIs.

Topics include:

- Non-blocking HTTP requests with `async` / `await`
- Explicit client timeouts
- HTTP error propagation
- JSON response validation
- Keeping external API calls behind small integration boundaries
- Avoiding credentials in source code

File:

`async_api_integration.py`

The example uses `httpx` as an optional dependency and keeps the integration
boundary provider-neutral.

---

## Day 52 — Streaming Responses

Day 52 applies Python generators and async generators to incremental response
production.

Topics include:

- Synchronous generators for chunked output
- Async generators for I/O-backed streams
- Server-Sent Events formatting
- Avoiding unnecessary response buffering
- Clean separation between producers and transport layers

File:

`streaming_responses.py`

---

## Day 53 — Async Streaming Concepts

Day 53 extends the previous streaming work into asynchronous control flow.

Topics include:

- Async generators
- Cooperative stream cancellation
- Bounded `asyncio.Queue` producer/consumer flow
- Backpressure through bounded buffering
- Keeping blocking work out of the event loop

File:

`async_streaming_concepts.py`

The example treats streaming as an asynchronous producer/consumer boundary and
makes cancellation and bounded buffering explicit.

---

## Day 54 — Background Tasks for AI Workloads

Day 54 applies Python background-task patterns to work that should not block a
latency-sensitive request path.

Topics include:

- Queue-backed background jobs
- Separating request handling from asynchronous work
- Job payloads and stable identifiers
- Retry-friendly task boundaries
- Keeping long-running AI ingestion work outside the request path
- Worker lifecycle and graceful shutdown

File:

`background_tasks_ai.py`

The example uses an `asyncio.Queue` to keep document embedding and index-refresh
work outside the latency-sensitive request path while preserving an explicit
worker lifecycle.

---

## Day 55 — Tool Execution Patterns

Day 55 introduces provider-neutral patterns for executing tools requested by an
agent.

Topics include:

- Tool registration
- Tool definitions
- Tool allowlists
- Argument validation
- Application-owned execution
- Permission checks
- Stable tool-result envelopes

File: `tool_execution_patterns.py`

---

## Day 56 — Async Agent / Tool Orchestration

Day 56 applies Python `asyncio` to agent workflows that execute tools without
blocking the event loop.

Topics include:

- Async tool handlers
- Tool registries
- Concurrent tool execution with `asyncio.gather`
- Per-tool failure capture
- Bounded agent iterations
- Separating orchestration from tool implementations

File:

`async_agent_tool_orchestration.py`

The example keeps tool registration and execution behind a small asynchronous
registry so the agent workflow does not depend on a specific tool provider.

---

## Day 57 — MCP Concepts and Client / Server Flow

Day 57 introduces a provider-neutral Python model of an MCP-style client and
server boundary.

Topics include:

- Tool definitions
- Resource definitions
- Capability discovery
- Client/server separation
- Structured tool invocation
- Resource reads
- Keeping protocol concerns separate from application services

File:

`mcp_concepts_client_server_flow.py`

The example models the client/server flow without coupling the learning example
to a particular MCP SDK.

---

## Day 58 — Testing LLM Integrations

Day 58 introduces provider-neutral testing patterns for LLM-backed services.

Topics include:

- Dependency injection for LLM clients
- Deterministic fake clients
- Request validation
- Response validation
- Capturing provider calls
- Testing provider boundaries without real API calls

File:

`testing_llm_integrations.py`

The example keeps external model behavior behind a small protocol so service
tests remain deterministic and do not require network access.

---

## Day 59 — Performance and Cost Considerations for AI APIs

Day 59 connects Python implementation choices with measurable AI API
performance and cost.

Topics include:

- Measuring operation latency with `perf_counter`
- Estimating input/output token cost
- Keeping pricing data separate from request logic
- Simple model/execution-policy selection
- Cache-aware execution decisions
- Context-size thresholds for expensive requests

File:

`performance_cost_ai_apis.py`

The example is provider-neutral and demonstrates policy boundaries without
making real external API calls.

---

## Day 60 — Python Review

Day 60 consolidates the Python concepts covered through the GenAI Engineering
phase.

Review areas:

- Core Python and object-oriented design
- Iterators, generators, decorators, and context managers
- Exception handling and type hints
- AsyncIO, threading, and multiprocessing
- HTTP/API integration and streaming patterns
- Testing, debugging, profiling, and observability
- Configuration, packaging, and dependency management
- Performance and AI API cost considerations

No new Python implementation is required. Existing examples are used to repair
weak areas and verify that the language features can be applied cleanly at a
backend service boundary.

---

## Day 61 — SOLID Principles in Python

Day 61 begins the System Design & LLD phase by applying SOLID principles to
backend-oriented Python components.

Topics include:

- Single Responsibility Principle
- Open / Closed Principle
- Liskov Substitution Principle
- Interface Segregation Principle
- Dependency Inversion Principle
- Composition over inheritance
- Protocol-based interfaces
- Dependency injection at construction time

File:

`solid_principles.py`

The example keeps the application service dependent on repository and notifier
contracts rather than concrete infrastructure classes.

---

## Day 62 — Factory and Strategy Design Patterns

Day 62 applies two reusable object-design patterns to backend-oriented Python
code.

Topics include:

- Factory pattern for controlled object creation
- Strategy pattern for interchangeable business behavior
- Explicit strategy registration
- Composition of application services from abstractions
- Runtime selection without spreading implementation-specific conditionals
- Trade-offs between useful abstraction and unnecessary indirection

File:

`factory_strategy.py`

The example uses expense reporting to show how a Factory can select a Strategy
while the application service remains independent of concrete report
implementations.

---

## Day 63 — Observer and Adapter Design Patterns

Day 63 applies Observer and Adapter patterns to backend-oriented Python code.

Topics include:

- Observer subject/subscriber relationship
- Explicit subscription and unsubscription
- Stable event contracts
- Adapter boundaries around incompatible external APIs
- Composition of Observer and Adapter
- Failure and lifecycle considerations for subscribers
- Avoiding unnecessary in-process coupling

File:

`observer_adapter.py`

The example keeps event publication independent from provider-specific
notification integration and demonstrates how an external client can be adapted
to the application's notification contract.

---

## Day 64 — Builder and Template Method

Day 64 applies two design patterns to backend-oriented Python code.

Topics include:

- Builder pattern for step-by-step object construction
- Immutable result objects
- Validation at the build boundary
- Template Method for fixed workflows
- Abstract hooks for customizable processing steps
- Choosing composition or inheritance deliberately
- Avoiding builders for objects that are already simple to construct

File:

`builder_template_method.py`

The example builds an API request explicitly and then processes it through a
stable workflow whose execution step can be customized by subclasses.

---

## Day 65 — Refactoring Legacy Code

Day 65 focuses on refactoring legacy backend code without changing the intended
behavior of the use case.

Topics include:

- Identifying mixed responsibilities
- Extracting domain policies
- Separating orchestration from calculations
- Dependency injection for replaceable collaborators
- Preserving behavior during refactoring
- Small, testable units and explicit boundaries
- Avoiding speculative abstractions

File:

`refactoring_legacy_code.py`

The example compares a mixed-responsibility pricing function with a refactored
service that separates discount policy and tax calculation while keeping the
same observable result.

---

## Day 66 — Clean Code and Code Review Checklist

Day 66 turns clean-code principles into a repeatable backend code-review pass.

Topics include:

- Correctness and boundary conditions
- Naming, readability, and control flow
- Responsibility boundaries and dependency design
- Python type hints and resource management
- Exception handling and sensitive-data safety
- API compatibility and backend boundaries
- Performance and database interaction
- Deterministic testing
- Prioritizing high-risk review findings

File:

`clean_code_review_checklist.md`

The checklist is intended to be used during review of the repository's existing
Python examples as well as future backend implementations.

---

## Day 67 — Concurrency Design Review

Day 67 reviews concurrency design choices for backend services.

Topics include:

- Shared mutable state and explicit lock ownership
- Bounded thread pools for independent I/O-oriented work
- Future ownership and deterministic result collection
- Avoiding unbounded concurrency
- Separating concurrency policy from business logic
- Reviewing failure, cancellation, and backpressure behavior

File:

`concurrency_design_review.py`

The example is framework-neutral and intentionally small so concurrency
boundaries can be reviewed without coupling the exercise to a web framework.

---

## Day 68 — Async Architecture Review

Day 68 reviews how asynchronous Python should be structured for backend
workloads rather than treating `async` as an automatic performance improvement.

Topics include:

- Explicit concurrency limits with `asyncio.Semaphore`
- Timeout boundaries around individual I/O operations
- Task ownership and cancellation
- Deterministic result collection with `asyncio.gather`
- Separating concurrency policy from business logic
- Avoiding unbounded task creation
- Backpressure and failure propagation

File:

`async_architecture_review.py`

The example provides a small framework-neutral pattern for bounded async work
that can be adapted to backend I/O workflows.

---

## Day 69 — Performance and Scalability Review

Day 69 reviews Python performance and scalability from a backend-engineering
perspective.

Topics include:

- Measure before optimizing
- Request-level latency and hot-path identification
- CPU-bound versus I/O-bound workloads
- Bounded batching to control memory
- Async/concurrent I/O and horizontal scaling
- Queues for burst smoothing
- Process-based parallelism for suitable CPU-bound workloads
- Avoiding premature optimization and unbounded concurrency

File:

`performance_scalability_review.py`

The example keeps the scaling decision workload-driven and provider-neutral.

---

## Day 71 — Python Interview Fundamentals

Day 71 reviews Python fundamentals through small runnable examples.

Topics include:

- Avoiding mutable default arguments
- Dictionary counting and hashable keys
- Lazy iteration with generators
- Dataclasses and immutable records
- Explicit exception behavior and type annotations

File: `interview_fundamentals.py`.

---

## Day 72 — OOP Interview Questions

Day 72 reviews object-oriented Python through interview-style questions on
encapsulation, abstraction, inheritance, polymorphism, composition, and SOLID.

Review artifact: `oop_interview_questions.md`.

Focus on explaining the trade-offs with small backend examples rather than
reciting definitions. Be ready to justify composition over inheritance when
behavior can vary independently, and to explain how dependency injection makes
services easier to test.

---

## Day 74 — AsyncIO and Concurrency Interview Review

Day 74 consolidates asynchronous programming and concurrency concepts for technical interviews.

Topics include:

- Coroutine, Task, and Future
- Event-loop blocking and async-compatible I/O
- `asyncio.gather()` and `TaskGroup`
- AsyncIO vs threading vs multiprocessing
- Bounded concurrency, cancellation, and timeouts
- Retry budgets and asynchronous testing

File: `asyncio_concurrency_interview.md`

---

## Day 75 — Memory and Performance Interview Review

Added `memory_performance_interview.md` covering Python memory management, profiling, performance bottlenecks, streaming, and backend troubleshooting scenarios.

---

## Day 76 — Coding Style and Debugging Interview Review

Added `coding_style_debugging_interview.md` covering maintainability, type hints, exception handling, code review, systematic production debugging, and profiling-versus-debugging questions.

---

## Day 78 — Practical Backend Coding Exercise

Added `practical_backend_coding_exercise.py`, a framework-independent task
service with input validation, a repository protocol, bounded pagination,
status transitions, explicit exceptions, and smoke checks. The in-memory
repository is for interview practice, not durable production storage.

---

## Day 79 — Mixed Timed Assessment

File: `mixed_timed_assessment.py`

The assessment combines generic chunking, selective retries for transient failures, and elapsed-time measurement. It emphasizes type hints, generator behavior, validation, and exception propagation. Run the file directly for smoke tests.

---

## Day 81 — Backend Python Review

File: `backend_python_review.py`

Reviews defensive parsing, validated pagination, generic batching, type hints, and retries limited to transient timeouts. Run the module directly to execute smoke tests.

---

## Day 82 — AsyncIO and Concurrency Review

File: `async_concurrency_review.py`

Reviews bounded asynchronous concurrency with a semaphore, order-preserving
results, validation, and smoke tests. Use it to explain when AsyncIO is suitable
for I/O-bound workloads and why blocking work should not run on the event loop.

---

## Day 83 — Testing and Observability Review

`day83_testing_observability_review.py` demonstrates:

- Measuring operation duration with `time.perf_counter()`.
- Logging failures with exception context while preserving exceptions.
- Recording request/error counts and status-code distributions.
- Returning a serializable metrics snapshot.

The counters are process-local teaching examples; use a metrics backend and
aggregation strategy for multi-process or distributed deployments.

---

## Day 84 — Packaging and Deployment Review

`day84_packaging_deployment_review.py` demonstrates fail-fast environment validation, runtime-version checks, and project-root discovery. It is a small review utility, not a replacement for the repository's actual packaging configuration.

---

## Day 86 — Security Review

File: `day86_security_review.py`

Reviews constant-time token comparison, secure random token generation, path traversal containment, and SHA-256 fingerprints for integrity demonstrations. The fingerprint helper is not password storage; use a password-hashing library for passwords.

