import assert from "node:assert/strict";
import { once } from "node:events";
import type { Server } from "node:http";
import { after, before, test } from "node:test";
import { createApp } from "../src/app.js";

let server: Server;
let baseUrl: string;

async function startServer(
	query: (queryText: string) => Promise<unknown>,
): Promise<void> {
	server = createApp({ query }).listen(0, "127.0.0.1");
	await once(server, "listening");
	const address = server.address();
	if (address === null || typeof address === "string") {
		throw new Error("Test server did not expose a TCP address.");
	}
	baseUrl = `http://127.0.0.1:${address.port}`;
}

before(async () => {
	await startServer(async () => ({ rows: [{ "?column?": 1 }] }));
});

after(async () => {
	await new Promise<void>((resolve, reject) => {
		server.close((error) => (error ? reject(error) : resolve()));
	});
});

test("liveness endpoint responds without checking the database", async () => {
	const response = await fetch(`${baseUrl}/api/health/live`);

	assert.equal(response.status, 200);
	assert.deepEqual(await response.json(), { status: "ok" });
});

test("readiness endpoint confirms the database query", async () => {
	const response = await fetch(`${baseUrl}/api/health/ready`);

	assert.equal(response.status, 200);
	assert.deepEqual(await response.json(), {
		status: "ready",
		services: { database: "ready" },
	});
});

test("readiness endpoint returns 503 when the database query fails", async () => {
	const unavailableServer = createApp({
		query: async () => {
			throw new Error("database unavailable");
		},
	}).listen(0, "127.0.0.1");
	await once(unavailableServer, "listening");
	const address = unavailableServer.address();
	if (address === null || typeof address === "string") {
		throw new Error("Test server did not expose a TCP address.");
	}

	try {
		const response = await fetch(
			`http://127.0.0.1:${address.port}/api/health/ready`,
		);

		assert.equal(response.status, 503);
		assert.deepEqual(await response.json(), {
			status: "not_ready",
			services: { database: "unavailable" },
		});
	} finally {
		await new Promise<void>((resolve, reject) => {
			unavailableServer.close((error) => (error ? reject(error) : resolve()));
		});
	}
});
