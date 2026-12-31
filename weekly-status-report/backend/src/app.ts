import express from "express";
import type { DatabaseProbe } from "./routes/health.js";
import { healthRoutes } from "./routes/health.js";

export function createApp(database: DatabaseProbe) {
	const app = express();

	app.disable("x-powered-by");
	app.use("/api/health", healthRoutes(database));

	return app;
}
