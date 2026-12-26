import pg from "pg";
import { config } from "./config.js";

const { Pool } = pg;

export const database = new Pool({
  connectionString: config.databaseUrl,
  max: 10,
  idleTimeoutMillis: 30_000,
  connectionTimeoutMillis: 5_000,
  ...(config.databaseSsl ? { ssl: { rejectUnauthorized: true } } : {}),
});

database.on("error", (error) => {
  // Do not log connection strings or query parameters.
  console.error("Unexpected PostgreSQL pool error", { name: error.name });
});
