import type { PoolConfig } from "pg";

export interface RuntimeConfig {
	host: string;
	port: number;
	database: PoolConfig;
}

function readPort(
	value: string | undefined,
	name: string,
	fallback: number,
): number {
	const port = value === undefined ? fallback : Number(value);
	if (!Number.isInteger(port) || port < 1 || port > 65535) {
		throw new Error(`${name} must be an integer between 1 and 65535.`);
	}
	return port;
}

export function loadRuntimeConfig(
	env: NodeJS.ProcessEnv = process.env,
): RuntimeConfig {
	const password = env.PGPASSWORD ?? env.POSTGRES_PASSWORD;
	if (!password) {
		throw new Error(
			"Set PGPASSWORD or POSTGRES_PASSWORD in the runtime environment.",
		);
	}

	return {
		host: env.HOST ?? "127.0.0.1",
		port: readPort(env.PORT, "PORT", 3000),
		database: {
			host: env.PGHOST ?? "127.0.0.1",
			port: readPort(env.PGPORT, "PGPORT", 5432),
			database: env.PGDATABASE ?? env.POSTGRES_DB ?? "weekly_status",
			user: env.PGUSER ?? env.POSTGRES_USER ?? "weekly_status",
			password,
		},
	};
}
