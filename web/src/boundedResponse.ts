/** Read a response body with a strict byte ceiling, including chunked responses without Content-Length. */
export async function readBoundedResponseText(response: Response, maxBytes = 65_536): Promise<string> {
  if (!Number.isSafeInteger(maxBytes) || maxBytes < 1) throw new Error("Invalid response size limit.");
  if (!response.body) return "";
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let bytesRead = 0;
  let text = "";
  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      bytesRead += value.byteLength;
      if (bytesRead > maxBytes) {
        try {
          await reader.cancel("Response exceeded its safety limit.");
        } catch {
          // Preserve the size-limit failure even if the underlying stream refuses cancellation.
        }
        throw new Error("Catalogue response exceeded its safety limit.");
      }
      text += decoder.decode(value, { stream: true });
    }
    return text + decoder.decode();
  } finally {
    reader.releaseLock();
  }
}
