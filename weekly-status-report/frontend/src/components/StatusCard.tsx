interface StatusCardProps {
	label: string;
	state: "checking" | "ready" | "unavailable" | "unknown";
}

const stateLabels: Record<StatusCardProps["state"], string> = {
	checking: "Checking",
	ready: "Ready",
	unavailable: "Unavailable",
	unknown: "Unknown",
};

export function StatusCard({ label, state }: StatusCardProps) {
	return (
		<section className="status-card" aria-label={`${label} status`}>
			<h2>{label}</h2>
			<p className={`status-value status-${state}`} role="status">
				<span className="status-dot" aria-hidden="true" />
				{stateLabels[state]}
			</p>
		</section>
	);
}
