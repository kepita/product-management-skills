// Notification channels for end customers (fictional).

export type Channel = "email" | "sms";

export const CHANNELS: Record<Channel, { enabled: boolean; flag?: string; note?: string }> = {
  email: { enabled: true },
  // SMS is built but switched off until the provider contract is signed (KST-121).
  sms: { enabled: false, flag: "sms_notifications", note: "blocked: provider contract" },
};

/** Messages sent for a self-service reschedule: confirmation now, reminder 24 hours before the visit. */
export const RESCHEDULE_MESSAGES = ["confirmation", "reminder_24h"] as const;
