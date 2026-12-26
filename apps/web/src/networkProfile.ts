export type NetworkProfile = {
  effectiveType: string;
  saveData: boolean;
  constrained: boolean;
  label: "standard" | "reduced-data" | "offline";
};

type NetworkInformation = EventTarget & {
  effectiveType?: string;
  saveData?: boolean;
};

type NavigatorWithConnection = Navigator & { connection?: NetworkInformation };

/** Read browser network hints only; never assumes a connection is available or charges the user. */
export function getNetworkProfile(
  navigatorLike: NavigatorWithConnection = navigator,
): NetworkProfile {
  if (navigatorLike.onLine === false) {
    return { effectiveType: "unknown", saveData: false, constrained: true, label: "offline" };
  }
  const connection = navigatorLike.connection;
  const effectiveType = connection?.effectiveType ?? "unknown";
  const saveData = connection?.saveData === true;
  const constrained = saveData || ["slow-2g", "2g"].includes(effectiveType);
  return {
    effectiveType,
    saveData,
    constrained,
    label: constrained ? "reduced-data" : "standard",
  };
}

/** Apply conservative fetch defaults when a caller opts into low-data mode. */
export function lowDataRequestInit(profile: NetworkProfile): RequestInit {
  return profile.constrained
    ? { cache: "no-cache", credentials: "same-origin" }
    : { credentials: "same-origin" };
}
