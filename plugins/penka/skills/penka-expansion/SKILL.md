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
