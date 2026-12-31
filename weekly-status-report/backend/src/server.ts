import { Pool } from "pg";
import { createApp } from "./app.js";
import { loadRuntimeConfig } from "./config/env.js";

const config = loadRuntimeConfig();
const pool = new Pool(config.database);
const app = createApp(pool);
const server = app.listen(config.port, config.host, () => {
	console.log(`Backend listening on ${config.host}:${config.port}`);
});

function shutdown(signal: string): void {
	console.log(`Received ${signal}; shutting down.`);
	server.close(() => {
		void pool.end().then(
			() => process.exit(0),
			() => process.exit(1),
		);
	});
}

process.on("SIGINT", () => shutdown("SIGINT"));
process.on("SIGTERM", () => shutdown("SIGTERM"));
