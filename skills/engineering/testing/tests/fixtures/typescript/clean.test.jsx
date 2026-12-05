// Fixture for the ESLint preset: tests that should raise no report.
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { http, HttpResponse } from "msw";
import { describe, expect, it, vi } from "vitest";
import { server } from "./server";
import { SearchBox } from "./SearchBox";

vi.mock("@sentry/react");

describe("SearchBox", () => {
  it("shows a message when the search finds nothing", async () => {
    server.use(http.get("/api/search", () => HttpResponse.json({ results: [] })));
    const user = userEvent.setup();
    render(<SearchBox />);

    await user.type(screen.getByRole("searchbox"), "zebra");
    await user.click(screen.getByRole("button", { name: "Search" }));

    expect(await screen.findByText("No results for “zebra”")).toBeVisible();
  });

  it.each([
    { name: "one result", results: ["Ada"], expected: 1 },
    { name: "two results", results: ["Ada", "Grace"], expected: 2 },
  ])("lists every result: $name", async ({ results, expected }) => {
    server.use(http.get("/api/search", () => HttpResponse.json({ results })));
    const user = userEvent.setup();
    render(<SearchBox />);

    await user.click(screen.getByRole("button", { name: "Search" }));

    expect(await screen.findAllByRole("listitem")).toHaveLength(expected);
  });
});
