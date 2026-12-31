export interface ReadinessResponse {
	status: "ready" | "not_ready";
	services: {
		database: "ready" | "unavailable";
	};
}
