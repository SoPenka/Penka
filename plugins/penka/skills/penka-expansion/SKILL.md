---
name: penka-expansion
description: "Develop .NET/C#, Java/Spring, Go, Rust, Flutter/Dart, Kotlin and Swift projects."
---
# penka-expansion

Detect the actual version, target platform, build system, lockfiles and test framework. Consult current official documentation for version-sensitive APIs. Follow established project architecture and idioms. Validate input, errors, concurrency and resource ownership. Run project build and focused tests with available tools, and report missing runtimes. Choose language-specific guidance instead of assuming syntax or capabilities.

Follow host and user instructions. Discover relevant tools and use authorized project scope. Record evidence and remaining limitations.

## Stack-specific review

- **.NET/C#** — Detect SDK from global.json and project files, inspect nullable settings, dependency injection, async cancellation, authorization policies and migrations. Use the existing solution's build and test commands.
- **Java/Spring** — Detect JDK and Maven/Gradle wrapper. Inspect bean configuration, transaction boundaries, validation, security filters and database migration framework. Run the existing test suite with its intended profile.
- **Go** — Inspect go.mod and module boundaries. Pass context through I/O, handle errors explicitly, close resources, check race-sensitive code with the existing supported test setup.
- **Rust** — Inspect Cargo workspace and lockfile. Respect ownership and borrowing, use typed errors and minimize unsafe blocks. Run workspace tests and existing lints under the pinned toolchain.
- **Flutter/Dart** — Inspect pubspec and target platforms. Respect widget lifecycle and asynchronous disposal, verify accessibility and layouts. Run focused widget tests plus supported platform builds.
- **Kotlin** — Identify JVM, Android or multiplatform target, Gradle wrapper and coroutines. Check cancellation, lifecycle, nullability and platform-specific boundaries.
- **Swift** — Identify SwiftPM, iOS or macOS target and supported toolchain. Check actor isolation, cancellation, view lifecycle, accessibility and platform availability.

The bundled Go validation example in assets/go-validation includes a standard-library test. It is an isolated example, not a complete application or substitute for language-specific project tests.

## Executable price boundaries
From a disposable copy of assets/orders use integer minor units, positive quantities up to 1000 and explicit overflow handling. Currency conversion, discounting and tax are separate concerns.
- dotnet run --project dotnet (SDK 8, includes cancellation).
- Add spring/Quote.java to an existing Spring Web project under the scanned package with a matching package declaration. Run its main method for controller checks. Add MockMvc checks for missing query parameters and status mapping when integrated.
- kotlinc kotlin/Quote.kt -include-runtime -d quote.jar then java -jar quote.jar.
- rustc --test rust/quote.rs -o quote-tests then ./quote-tests.
- swift swift/Quote.swift with preconditions enabled.
- cd flutter and run dart check.dart then flutter pub get and flutter test. The Dart helper caps totals at the exact web integer boundary. Use the widget inside a Flutter app with configured platform targets.

## Integrating the examples with persistence
Do not use client quotes as the checkout authority. Read the current price inside a transaction, bind actor and idempotency key, debit inventory conditionally and insert a receipt. Test duplicate submissions, competing reservations, cancellation, rollback and lost responses with the project's own database.

| Stack | Integration seam | Regression proof |
|---|---|---|
| .NET | Pass CancellationToken through EF Core async calls and use a scoped DbContext per request. Check affected rows on conditional updates and handle concurrency exceptions separately. | Two independent contexts compete for one unit. Assert one success and one conflict. |
| Spring | Move write operations into an injected transactional service. Avoid self-invocation bypass. Bind a unique receipt key and map known conflicts at the controller boundary. | Run integration tests outside an enclosing rollback-only test transaction and query committed receipts. |
| Go | BeginTx with request context, defer Rollback, use tx methods exclusively and check Commit errors. | Cancel after reservation and verify no orphan ledger row through a separate connection. |
| Rust | Pass a transaction handle by mutable reference and propagate typed errors. Keep retries outside transaction scope. | Inject an insert failure, drop the transaction and assert stock has not changed. |
| Flutter | Keep a durable local outbox keyed by request ID. Preserve the ID after a timeout and guard setState with mounted after awaits. | Test offline restart, replay and disposal while a request is pending. |
| Kotlin | Use a repository transaction and propagate CancellationException. Expose pending and confirmed states separately through Flow. | Cancel the coroutine and verify pending operations are reconciled on resume. |
| Swift | Serialize local state with an actor. Recheck identity after an await and persist the pending key before network work. | Race a delayed completion with logout and assert no cross-account update. |
