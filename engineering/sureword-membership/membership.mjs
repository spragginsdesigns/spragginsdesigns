// Inputs are verified, normalized snapshots for one synthetic subscription.
export function applySnapshot(current, incoming) {
  if (current) {
    const olderPeriod = incoming.period < current.period;
    const staleRevision = incoming.period === current.period &&
      incoming.revision <= current.revision;
    if (olderPeriod || staleRevision) return current;
  }
  return { ...incoming };
}
