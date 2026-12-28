export type NetworkProfile = {
  effectiveType: string;
  saveData: boolean;
  downlinkMbps: number | null;
  rttMs: number | null;
  constrained: boolean;
  label: "standard" | "reduced-data" | "offline";
  reason: "offline" | "data-saver" | "slow-2g" | "2g" | "3g" | "low-downlink" | "high-latency" | "normal";
};

type NetworkInformation = EventTarget & {
  effectiveType?: string;
  saveData?: boolean;
  downlink?: number;
  rtt?: number;
};

type NavigatorWithConnection = Pick<Navigator, "onLine"> & {
  connection?: NetworkInformation;
};

/** Read optional browser network hints without treating missing hints as a fast connection. */
export function getNetworkProfile(
  navigatorLike: NavigatorWithConnection = typeof navigator === "undefined" ? { onLine: true } : navigator,
): NetworkProfile {
  if (navigatorLike.onLine === false) {
    return {
      effectiveType: "unknown",
      saveData: false,
      downlinkMbps: null,
      rttMs: null,
      constrained: true,
      label: "offline",
      reason: "offline",
    };
  }

  const connection = navigatorLike.connection;
  const effectiveType = connection?.effectiveType ?? "unknown";
  const saveData = connection?.saveData === true;
  const downlinkMbps = typeof connection?.downlink === "number"
    && Number.isFinite(connection.downlink) && connection.downlink >= 0
    ? connection.downlink
    : null;
  const rttMs = typeof connection?.rtt === "number"
    && Number.isFinite(connection.rtt) && connection.rtt >= 0
    ? connection.rtt
    : null;

  let reason: NetworkProfile["reason"] = "normal";
  if (saveData) reason = "data-saver";
  else if (effectiveType === "slow-2g") reason = "slow-2g";
  else if (effectiveType === "2g") reason = "2g";
  else if (effectiveType === "3g") reason = "3g";
  else if (downlinkMbps !== null && downlinkMbps <= 1.2) reason = "low-downlink";
  else if (rttMs !== null && rttMs >= 800) reason = "high-latency";

  const constrained = reason !== "normal";
  return {
    effectiveType,
    saveData,
    downlinkMbps,
    rttMs,
    constrained,
    label: constrained ? "reduced-data" : "standard",
    reason,
  };
}

/** Apply a conservative same-origin JSON request policy; do not disable normal browser caching. */
export function lowDataRequestInit(profile: NetworkProfile): RequestInit {
  return {
    credentials: "same-origin",
    headers: { Accept: "application/json" },
    cache: "default",
    // Progressive enhancement: browsers that support Fetch Priority can schedule
    // constrained-network catalogue requests below interactive/high-priority work.
    priority: profile.constrained ? "low" : "auto",
  } as RequestInit & { priority: "low" | "auto" };
}
