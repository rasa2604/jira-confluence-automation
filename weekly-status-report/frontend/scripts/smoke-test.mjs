const baseUrl = process.env.SMOKE_BASE_URL ?? "http://127.0.0.1:8080";

try {
  const response = await fetch(`${baseUrl}/api/health/ready`);
  const body = await response.json();

  if (!response.ok || body.status !== "ready" || body.services?.database !== "ready") {
    throw new Error(`Readiness check failed with HTTP ${response.status}.`);
  }

  console.log("Frontend proxy reached the backend and PostgreSQL is ready.");
} catch (error) {
  const message = error instanceof Error ? error.message : "Unknown connection error.";
  console.error(`Smoke test failed for ${baseUrl}: ${message}`);
  process.exitCode = 1;
}
