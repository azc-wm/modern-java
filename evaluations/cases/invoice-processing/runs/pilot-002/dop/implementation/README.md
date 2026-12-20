# Invoice Processing

Java 21 invoice processing example using Gradle and JUnit 5. There are no application framework or runtime library dependencies.

## Build and run

```sh
gradle test
gradle run
```

The demo creates and finalizes a USD invoice and prints its calculated amount. Payment execution is available through the in-memory `PaymentProvider.InMemory`, which consumes queued outcomes.

