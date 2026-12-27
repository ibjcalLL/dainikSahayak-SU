function parseDateOnly(value: string): number {
  if (typeof value !== "string" || !/^\\d{4}-\\d{2}-\\d{2}$/.test(value)) {
    throw new Error("Leave dates must use YYYY-MM-DD.");
  }
  const [year, month, day] = value.split("-").map(Number);
  const date = new Date(0);
  date.setUTCHours(0, 0, 0, 0);
  date.setUTCFullYear(year, month - 1, day);
  if (date.getUTCFullYear() !== year || date.getUTCMonth() !== month - 1 || date.getUTCDate() !== day) {
    throw new Error("Leave date is not a valid calendar date.");
  }
  return date.getTime();
}

/** Calculate inclusive calendar days in UTC, independent of device timezone or DST. */
export function calculateInclusiveLeaveDays(startDate: string, endDate: string): number {
  const start = parseDateOnly(startDate);
  const end = parseDateOnly(endDate);
  if (end < start) throw new Error("Leave end date must not be before its start date.");
  const days = (end - start) / 86_400_000 + 1;
  if (!Number.isSafeInteger(days) || days > 366) throw new Error("Leave date range must not exceed 366 inclusive days.");
  return days;
}
