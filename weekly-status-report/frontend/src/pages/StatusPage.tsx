import { useCallback, useEffect, useState } from "react";
import { StatusCard } from "../components/StatusCard.js";
import { getReadiness } from "../services/healthApi.js";
import type { ReadinessResponse } from "../types/health.js";

export function StatusPage() {
	const [readiness, setReadiness] = useState<ReadinessResponse | null>(null);
	const [backendUnavailable, setBackendUnavailable] = useState(false);
	const [isLoading, setIsLoading] = useState(false);

	const refresh = useCallback(async () => {
		setIsLoading(true);
		setBackendUnavailable(false);
		try {
			setReadiness(await getReadiness());
		} catch {
			setReadiness(null);
			setBackendUnavailable(true);
		} finally {
			setIsLoading(false);
		}
	}, []);

	useEffect(() => {
		void refresh();
	}, [refresh]);

	const backendState = isLoading
		? "checking"
		: backendUnavailable
			? "unavailable"
			: readiness
				? "ready"
				: "unknown";
	const databaseState = isLoading
		? "checking"
		: readiness?.services.database === "ready"
			? "ready"
			: readiness
				? "unavailable"
				: "unknown";

	return (
		<main className="page-shell">
			<header className="page-header">
				<p className="eyebrow">Foundation prototype</p>
				<h1>Weekly Status Report Generator</h1>
				<p className="intro">
					A small local app foundation. Report generation and Jira integration
					are not enabled yet.
				</p>
			</header>

			<section className="status-panel" aria-labelledby="status-heading">
				<div className="panel-heading">
					<div>
						<p className="eyebrow">System check</p>
						<h2 id="status-heading">Service status</h2>
					</div>
					<button
						type="button"
						onClick={() => void refresh()}
						disabled={isLoading}
					>
						{isLoading ? "Checking..." : "Refresh"}
					</button>
				</div>

				<div className="status-grid">
					<StatusCard label="Backend API" state={backendState} />
					<StatusCard label="PostgreSQL database" state={databaseState} />
				</div>

				{backendUnavailable && (
					<p className="error-message" role="alert">
						The backend could not be reached. Start the Docker Compose app and
						try again.
					</p>
				)}
				{readiness?.status === "not_ready" && (
					<p className="error-message" role="alert">
						The backend is running, but PostgreSQL is not ready yet.
					</p>
				)}
			</section>
		</main>
	);
}
