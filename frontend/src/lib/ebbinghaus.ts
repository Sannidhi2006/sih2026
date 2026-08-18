/**
 * Ebbinghaus-Weibull Retention and Memory Stability Engine
 * R(t) = exp(- (t / S)^alpha)
 */

export interface EbbinghausCurvePoint {
  day: number;
  retentionOld: number;
  retentionNew: number;
}

export function calculateRetention(
  daysElapsed: number,
  stabilityDays: number,
  alpha = 0.5
): number {
  if (stabilityDays <= 0) return 0;
  const exponent = Math.pow(daysElapsed / stabilityDays, alpha);
  return Math.exp(-exponent);
}

export function generateReboundCurveData(
  oldStabilityDays: number,
  newStabilityDays: number,
  totalDays = 30,
  step = 1
): EbbinghausCurvePoint[] {
  const points: EbbinghausCurvePoint[] = [];
  for (let d = 0; d <= totalDays; d += step) {
    points.push({
      day: d,
      retentionOld: Math.max(0, Math.min(1, calculateRetention(d, oldStabilityDays))),
      retentionNew: Math.max(0, Math.min(1, calculateRetention(d, newStabilityDays))),
    });
  }
  return points;
}
