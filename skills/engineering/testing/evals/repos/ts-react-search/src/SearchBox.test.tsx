import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, it } from "vitest";
import { SearchBox } from "./SearchBox";

it("lists the people the search finds", async () => {
  const user = userEvent.setup();
  render(<SearchBox />);

  await user.type(screen.getByRole("searchbox"), "ada");
  await user.click(screen.getByRole("button", { name: "Search" }));

  expect(await screen.findByRole("listitem")).toHaveTextContent("Ada Lovelace");
});
