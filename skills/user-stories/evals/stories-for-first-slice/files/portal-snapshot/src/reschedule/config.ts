// Self-service rescheduling configuration (fictional).

/** How far ahead customers can pick a new slot. */
export const SLOT_WINDOW_DAYS = 14;

/** Reschedule link validity. Was 1 hour for accounts created before 2025 (bug KST-119, fixed in PR #232). */
export const LINK_TTL_HOURS = 168;

/**
 * Customers can't reschedule within this many hours of the visit.
 * Fixed at 24 for now; per-company configuration is KST-115 (in review, not merged).
 */
export const DEFAULT_CUTOFF_HOURS = 24;
