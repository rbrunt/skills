// Test-file rules for an ESLint flat config.
//
//   import testRules from "./eslint-tests.mjs";
//   export default [...yourConfig, ...testRules];
//
// Needs @vitest/eslint-plugin and eslint-plugin-testing-library. For Jest,
// import eslint-plugin-jest instead and set RUNNER to "jest": the rule names
// below exist in both plugins.
//
// The last block sets no-restricted-syntax for test files; if your config
// already restricts syntax there, merge the selectors into one list.
import runnerPlugin from "@vitest/eslint-plugin";
import testingLibrary from "eslint-plugin-testing-library";

const RUNNER = "vitest";
const TEST_FILES = ["**/*.{test,spec}.{js,jsx,ts,tsx}", "**/__tests__/**/*.{js,jsx,ts,tsx}"];
const COMPONENT_TEST_FILES = ["**/*.{test,spec}.{jsx,tsx}", "**/__tests__/**/*.{jsx,tsx}"];

export default [
  {
    files: TEST_FILES,
    plugins: { [RUNNER]: runnerPlugin },
    rules: {
      [`${RUNNER}/expect-expect`]: "error",
      [`${RUNNER}/valid-expect`]: "error",
      [`${RUNNER}/no-standalone-expect`]: "error",
      [`${RUNNER}/no-conditional-expect`]: "error",
      [`${RUNNER}/no-conditional-in-test`]: "error",
      [`${RUNNER}/no-identical-title`]: "error",
      [`${RUNNER}/no-focused-tests`]: "error",
      [`${RUNNER}/no-disabled-tests`]: "warn",
      [`${RUNNER}/no-commented-out-tests`]: "warn",
    },
  },
  {
    files: COMPONENT_TEST_FILES,
    ...testingLibrary.configs["flat/react"],
    rules: {
      ...testingLibrary.configs["flat/react"].rules,
      "testing-library/no-node-access": "error",
      "testing-library/no-container": "error",
      "testing-library/prefer-user-event": "error",
    },
  },
  {
    files: TEST_FILES,
    rules: {
      "no-restricted-syntax": [
        "warn",
        {
          selector:
            "CallExpression[callee.object.name=/^(vi|jest)$/][callee.property.name='mock'][arguments.0.value=/^(\\.{1,2}|@|~)\\//]",
          message:
            "Mocks a module of this project. Test with the real module and stub the network with MSW; if the user agreed to this mock, disable the line with the reason.",
        },
        {
          selector: "CallExpression[callee.name='expect'][arguments.0.type='Literal']",
          message: "expect(<literal>) asserts a constant. Assert the value the code produced.",
        },
      ],
    },
  },
];
