import { Router } from "express";

export interface DatabaseProbe {
	query: (queryText: string) => Promise<unknown>;
}

export function healthRoutes(database: DatabaseProbe): Router {
	const router = Router();

	router.get("/live", (_request, response) => {
		response.status(200).json({ status: "ok" });
	});

	router.get("/ready", async (_request, response) => {
		try {
			await database.query("SELECT 1");
			response.status(200).json({
				status: "ready",
				services: { database: "ready" },
			});
		} catch {
			response.status(503).json({
				status: "not_ready",
				services: { database: "unavailable" },
			});
		}
	});

	return router;
}
