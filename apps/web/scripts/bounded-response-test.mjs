import assert from "node:assert/strict";
import { readBoundedResponseText } from "../src/boundedResponse.ts";

const bengali = "বাংলা সহায়ক";
const encoded = new TextEncoder().encode(bengali);
const splitStream = new ReadableStream({
  start(controller) {
    controller.enqueue(encoded.slice(0, 3));
    controller.enqueue(encoded.slice(3, 8));
    controller.enqueue(encoded.slice(8));
    controller.close();
  }
});
assert.equal(await readBoundedResponseText(new Response(splitStream), encoded.length), bengali,
  "streaming UTF-8 decoding preserves Indic text split across network chunks");

const oversized = new ReadableStream({
  start(controller) {
    controller.enqueue(new Uint8Array(4));
    controller.enqueue(new Uint8Array(4));
  }
});
await assert.rejects(() => readBoundedResponseText(new Response(oversized), 7),
  /exceeded its safety limit/, "chunked bodies without Content-Length are stopped at the byte ceiling");
await assert.rejects(() => readBoundedResponseText(new Response("x"), 0),
  /Invalid response size limit/, "invalid byte ceilings are rejected");
assert.equal(await readBoundedResponseText(new Response(null), 10), "", "empty response bodies are supported");
console.log("PASS: bounded response streaming, UTF-8 chunking and oversized-body rejection");
