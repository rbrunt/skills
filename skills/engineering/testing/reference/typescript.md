# TypeScript

Runner-agnostic: Vitest, Jest and Rstest share the same API shape. Use the repo's runner and its own spelling (`vi` or `jest`).

## Tools

| Need | Tool |
|---|---|
| React components | Testing Library with `@testing-library/user-event` |
| HTTP at the edge | MSW, in Node and the browser |
| End to end | Playwright |
| Properties | fast-check |
| Clock | the runner's fake timers |
| Coverage | the runner's coverage (V8 provider, `lcov` reporter), `diff-cover` for changed lines |
| Mutation | Stryker, with the runner plugin for the repo's runner |
| Lint | ESLint with the test preset |

## Presets

- [templates/eslint-tests.mjs](../templates/eslint-tests.mjs): test-file rules from the runner's ESLint plugin and `eslint-plugin-testing-library`, plus restrictions on mocking relative modules and on `expect(<literal>)`. Merge into the flat config. Rule names can shift between plugin versions; run ESLint once after merging and fix any unknown rule it reports.
- [templates/stryker.config.json](../templates/stryker.config.json): Stryker with the Vitest runner and incremental mode. Swap the runner for Jest.

Offer each preset to the user before changing their config.

## Commands

```sh
npx vitest run --coverage --coverage.provider=v8 --coverage.reporter=lcov
diff-cover coverage/lcov.info --compare-branch=origin/main   # changed lines left uncovered
npx stryker run --mutate "src/pricing.ts,src/cart.ts"         # mutate only the files under review
npx eslint --rule "complexity: [warn, 10]" src/               # branch-heavy functions
```

`diff-cover` is a Python tool (`uvx diff-cover`); it reads lcov as well as Cobertura.

## Conventions

- **Queries**: `getByRole`, `getByLabelText`, `getByText`, in that order of preference. `findBy…` for anything that appears asynchronously.
- **Interaction**: `const user = userEvent.setup()` then `await user.click(...)`, never `fireEvent` for user actions.
- **MSW**: one `setupServer` per test environment, listening with `onUnhandledRequest: "error"`, reset after each test. Override handlers per test for error and empty responses.
- **Backend**: test handlers and services through their public interface (an HTTP call with `supertest` or the framework's inject API, or the service function) with doubles only at the edge.
- **Playwright**: a few critical journeys. Role-based locators. Stub only third-party services with `page.route`.
