# Doubles

## The edge

Use a double for:

- **Outbound side effects** the test cannot or should not cause: email, SMS, payments, third-party HTTP APIs, message publishing.
- **Nondeterminism**: the clock, randomness, generated ids.

Everything inside the edge (your modules, your database, the filesystem) is real, or a fake when the real thing is too slow or awkward. Mocks elsewhere are a choice the user makes with the trade-off in front of them, and the reason goes in the testing record.

## Ladder

Prefer the highest rung that is practical:

1. **Real**: the actual implementation. Highest fidelity.
2. **Fake**: a working, simplified implementation behind the same interface: an in-memory repository, an outbox list that records sent emails, a fake clock.
3. **Stub**: returns canned answers. MSW handlers and `respx`/`responses` routes are stubs at the network edge.
4. **Mock**: records calls so the test can assert on them. Use only when the call itself is the outcome and no fake can record it.

Assert side effects as outcomes: "the outbox holds one email to ada@example.com with subject Receipt", read from the fake, over "`send` was called with these arguments".

## Trade-offs to put to the user

| Dependency | Options | Trade-off |
|---|---|---|
| Database | Real engine in a container (testcontainers) · SQLite or embedded substitute · in-memory fake repository | Container: full fidelity (constraints, SQL dialect, transactions), slower start, needs Docker. Substitute: fast, but dialect gaps hide bugs. Fake: fastest, tests only your logic, and the fake can drift from the real store unless contract tests run against both. |
| Own HTTP service | Real service in-process · MSW/`respx` stub from its contract · contract test (e.g. Pact) | In-process is honest but couples suites; stubs are fast but can drift; contracts catch drift at a cost to set up. |
| Filesystem | Real temp dir (`tmp_path`, `fs.mkdtemp`) · in-memory fs | Real temp dirs are usually fast enough; choose in-memory only when the count of tests makes it matter. |
| React custom hook with network calls | Render the real hook, network via MSW · mock the hook | MSW keeps tests honest about loading and error states; mocking the hook is simpler for components far from it, and safe when MSW-backed tests cover the hook itself. |
| Queue or event bus | Real broker in a container · in-memory fake that records messages | Fake is fast and easy to assert on; the real broker catches serialisation and delivery semantics. |

Make the recommendation, give the cost of each option in a line, and let the user choose.

## Recipes

- **Clock**: inject a clock, or freeze it (`time-machine` or `freezegun`; `vi.useFakeTimers()` / `jest.useFakeTimers()`). Never sleep.
- **Randomness and ids**: inject a seeded generator or id factory.
- **HTTP in TypeScript**: MSW, with `onUnhandledRequest: "error"` so an unplanned request fails loudly.
- **HTTP in Python**: `respx` for httpx, `responses` for requests; both can fail on unmatched requests.
