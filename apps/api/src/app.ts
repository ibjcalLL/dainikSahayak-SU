import Fastify, { type FastifyInstance } from "fastify";
import helmet from "@fastify/helmet";
import rateLimit from "@fastify/rate-limit";
import { config } from "./config.js";
import { database } from "./database.js";

export async function buildApp(): Promise<FastifyInstance> {
  const app = Fastify({
    logger: { level: config.logLevel, redact: ["req.headers.authorization", "req.headers.cookie"] },
    bodyLimit: 1_048_576,
    trustProxy: false,
  });

  await app.register(helmet);
  await app.register(rateLimit, { max: 100, timeWindow: "1 minute" });

  app.get("/health/live", async () => ({ status: "ok" }));

  app.get("/health/ready", async (_request, reply) => {
    try {
      await database.query("SELECT 1");
      return { status: "ready", database: "reachable" };
    } catch {
      return reply.code(503).send({ status: "not_ready" });
    }
  });

  app.get("/api/v1/meta", async () => ({
    service: "dainik-sahayak-api",
    apiVersion: "v1",
    environment: config.nodeEnv,
  }));

  app.addHook("onClose", async () => {
    await database.end();
  });

  return app;
}
