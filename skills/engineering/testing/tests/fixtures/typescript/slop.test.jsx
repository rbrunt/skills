// Fixture for the ESLint preset: every line marked `expect: RULE` must be
// reported with that rule, and nothing else in this file may be.
import { render, screen, fireEvent } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { SearchBox } from "./SearchBox";

vi.mock("./useSearch"); // expect: no-restricted-syntax

describe("SearchBox", () => {
  it("renders", () => { // expect: vitest/expect-expect
    render(<SearchBox />);
  });

  it("is true", () => {
    expect(true).toBe(true); // expect: no-restricted-syntax
  });

  it("reads the DOM directly", () => {
    const { container } = render(<SearchBox />);
    expect(container.querySelector(".results")).toBeNull(); // expect: testing-library/no-node-access testing-library/no-container
  });

  it("clicks with fireEvent", () => {
    render(<SearchBox />);
    fireEvent.click(screen.getByRole("button")); // expect: testing-library/prefer-user-event
    expect(screen.getByRole("list")).toBeVisible();
  });

  it("asserts conditionally", () => {
    render(<SearchBox />);
    if (screen.queryByRole("list")) { // expect: vitest/no-conditional-in-test
      expect(screen.getByRole("list")).toBeVisible(); // expect: vitest/no-conditional-expect
    }
  });

  it.only("is focused", () => { // expect: vitest/no-focused-tests
    expect(screen.getByRole("list")).toBeVisible();
  });
});
