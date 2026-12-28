export type DownloadAnchor = {
  href: string;
  download: string;
  hidden: boolean | string;
  click(): void;
  remove(): void;
};

export type BlobDownloadEnvironment = {
  createObjectURL(blob: Blob): string;
  revokeObjectURL(url: string): void;
  createAnchor(): DownloadAnchor;
  appendAnchor(anchor: DownloadAnchor): void;
  schedule(callback: () => void): void;
};

const browserEnvironment: BlobDownloadEnvironment = {
  createObjectURL: blob => URL.createObjectURL(blob),
  revokeObjectURL: url => URL.revokeObjectURL(url),
  createAnchor: () => document.createElement("a"),
  appendAnchor: anchor => document.body.appendChild(anchor as HTMLAnchorElement),
  schedule: callback => window.setTimeout(callback, 0)
};

/** Download a generated Blob and release its object URL after the click has been dispatched. */
export function downloadBlob(blob: Blob, filename: string, environment: BlobDownloadEnvironment = browserEnvironment): void {
  if (!(blob instanceof Blob)) throw new Error("A generated document is required for download.");
  if (typeof filename !== "string" || filename.trim().length === 0 || /[\\u0000-\\u001f\\u007f/\\\\]/.test(filename)) {
    throw new Error("A safe download filename is required.");
  }

  const url = environment.createObjectURL(blob);
  let anchor: DownloadAnchor | null = null;
  let appended = false;
  try {
    anchor = environment.createAnchor();
    anchor.href = url;
    anchor.download = filename;
    anchor.hidden = true;
    environment.appendAnchor(anchor);
    appended = true;
    anchor.click();
    environment.schedule(() => environment.revokeObjectURL(url));
  } catch (error) {
    environment.revokeObjectURL(url);
    throw error;
  } finally {
    if (anchor && appended) anchor.remove();
  }
}
