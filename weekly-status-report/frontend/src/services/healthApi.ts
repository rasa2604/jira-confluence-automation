import type { ReadinessResponse } from "../types/health.js";

function isReadinessResponse(value: unknown): value is ReadinessResponse {
	if (
		typeof value !== "object" ||
		value === null ||
		!("services" in value) ||
		!("status" in value)
	) {
		return false;
	}

	const response = value as { status: unknown; services: unknown };
	if (
		typeof response.services !== "object" ||
		response.services === null ||
		!("database" in response.services)
	) {
		return false;
	}

	const services = response.services as { database: unknown };
	return (
		(response.status === "ready" || response.status === "not_ready") &&
		(services.database === "ready" || services.database === "unavailable")
	);
}

export async function getReadiness(): Promise<ReadinessResponse> {
	const response = await fetch("/api/health/ready");
	const body: unknown = await response.json();

	if (
		!isReadinessResponse(body) ||
		(response.status !== 200 && response.status !== 503)
	) {
		throw new Error("The backend returned an invalid readiness response.");
	}

	return body;
}
