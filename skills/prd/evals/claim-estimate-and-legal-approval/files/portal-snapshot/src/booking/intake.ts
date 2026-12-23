// Booking intake: what an end customer or helpdesk submits when reporting a fault (fictional).

export interface BookingRequest {
  siteId: string;
  /** Free text. This is all we currently know about the fault. */
  description: string;            // max 2,000 characters
  contact: {
    name: string;
    email?: string;
    phone?: string;
  };
  preferredWindow?: { from: string; to: string }; // ISO timestamps
  // No installation type, model, serial number, error code or photos are collected today.
}

export const DESCRIPTION_MAX_LENGTH = 2000;

export function validateBooking(req: BookingRequest): string[] {
  const errors: string[] = [];
  if (!req.description || req.description.trim().length < 5) errors.push("description_too_short");
  if (req.description && req.description.length > DESCRIPTION_MAX_LENGTH) errors.push("description_too_long");
  if (!req.contact.email && !req.contact.phone) errors.push("contact_required");
  return errors;
}
