# References

This document collects the conceptual foundations, technical specifications, and complementary resources that inform Modern Java.

The principles and recommendations in this repository represent an independent synthesis of these sources, practical engineering experience, and explicit design trade-offs. Inclusion does not imply endorsement of every recommendation made by a source.

## Data-Oriented Programming

### Books

- Chris Kiehl. [Data-Oriented Programming in Java](https://www.manning.com/books/data-oriented-programming-in-java). Manning, 2026.
  - Semantic data modeling, identity and values, immutability, algebraic data types, and the separation of data from operations.

### Articles

- Brian Goetz. [Data Oriented Programming in Java](https://www.infoq.com/articles/data-oriented-programming-java/). InfoQ, 2022.
  - Foundational principles of data-oriented programming in Java.

- Nicolai Parlog. [Data-Oriented Programming in Java — Version 1.1](https://inside.java/2024/05/23/dop-v1-1-introduction/). Inside Java, 2024.
  - Refined data-oriented programming principles and their relationship with modern Java language features.

- Àxel (azc-wm). [Type Patterns for Domain Modeling I: From Values to Valid States](https://azc-wm.dev/blog/type-patterns-for-domain-modeling/).
  - Semantic identity, constrained values, valid states, heterogeneous outcomes, and type-driven domain modeling.

## Java Architecture

### Complementary resources

- Alistair Cockburn. [Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture/).
  - Ports and adapters, infrastructure isolation, and separation between application logic and external systems.

- Spring Modulith. [Fundamentals](https://docs.spring.io/spring-modulith/reference/fundamentals.html).
  - Application modules, exposed contracts, internal implementation components, and structural boundaries.

## Java Language and Platform

### Specifications

- Oracle. [The Java Language Specification](https://docs.oracle.com/javase/specs/jls/se21/html/index.html).
  - [Names and Access Control](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html).
  - [Packages and Modules](https://docs.oracle.com/javase/specs/jls/se21/html/jls-7.html).
  - [Classes](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html).
  - [Interfaces](https://docs.oracle.com/javase/specs/jls/se21/html/jls-9.html).

### Java Enhancement Proposals

- [JEP 395: Records](https://openjdk.org/jeps/395).
- [JEP 409: Sealed Classes](https://openjdk.org/jeps/409).
- [JEP 440: Record Patterns](https://openjdk.org/jeps/440).
- [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441).

### API documentation

- [Optional](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Optional.html).
- [List](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html).
- [Collections](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Collections.html).
- [Objects](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Objects.html).

## Agent Skills and Knowledge Architecture

### Specifications

- [Agent Skills Specification](https://agentskills.io/specification).
  - Portable skill structure, metadata, supporting resources, and progressive disclosure.

- [AGENTS.md](https://agents.md/).
  - Repository-level instructions and agent-oriented development conventions.

## Complementary Implementations

- Chris Kiehl. [Data-Oriented Programming in Java — Book Examples](https://github.com/chriskiehl/Data-Oriented-Programming-In-Java-Book).
  - Practical examples accompanying the book.

- Juan Antonio Breña Moral. [Plinth](https://github.com/jabrena/plinth).
  - Related work on reusable Java engineering skills for coding agents.
