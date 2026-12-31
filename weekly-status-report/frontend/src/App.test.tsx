import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { App } from "./App.js";
import { getReadiness } from "./services/healthApi.js";

vi.mock("./services/healthApi.js", () => ({
	getReadiness: vi.fn(),
}));

const mockedGetReadiness = vi.mocked(getReadiness);

afterEach(() => {
	cleanup();
	vi.resetAllMocks();
});

describe("foundation status page", () => {
	it("shows ready backend and database states", async () => {
		mockedGetReadiness.mockResolvedValue({
			status: "ready",
			services: { database: "ready" },
		});

		render(<App />);

		expect(await screen.findAllByText("Ready")).toHaveLength(2);
		expect(
			screen.getByText(
				/report generation and Jira integration are not enabled yet/i,
			),
		).toBeInTheDocument();
	});

	it("shows an actionable message when the backend cannot be reached", async () => {
		mockedGetReadiness.mockRejectedValue(new Error("connection refused"));

		render(<App />);

		expect(await screen.findByRole("alert")).toHaveTextContent(
			"The backend could not be reached. Start the Docker Compose app and try again.",
		);
	});
});
