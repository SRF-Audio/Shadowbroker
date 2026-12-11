import type { DistanceUnit } from '@/lib/distanceUnit';

export const KNOTS_TO_MPH = 1.150779;
export const KNOTS_TO_KMH = 1.852;
export const NM_TO_MILES = 1.150779;
export const NM_TO_KM = 1.852;
export const METERS_PER_FOOT = 0.3048;

export type TrackReadout = {
  lng: number;
  lat: number;
  heading: number | null;
  speedKnots: number | null;
  altitudeMeters: number | null;
};

type ReadoutSource = {
  true_track?: number | null;
  cog?: number | null;
  heading?: number | null;
  speed_knots?: number | null;
  sog?: number | null;
  alt?: number | null;
};

function finite(value: unknown): value is number {
  return typeof value === 'number' && Number.isFinite(value);
}

export function formatHeading(degrees: number | null): string {
  if (!finite(degrees)) return '---';
  const rounded = Math.round(((degrees % 360) + 360) % 360);
  return String(rounded === 0 ? 360 : rounded).padStart(3, '0');
}

export function formatSpeed(knots: number | null, unit: DistanceUnit): string {
  if (!finite(knots) || knots < 0) return '---';
  return unit === 'km'
    ? `${Math.round(knots * KNOTS_TO_KMH)} km/h`
    : `${Math.round(knots * KNOTS_TO_MPH)} mph`;
}

export function formatFlightLevel(altitudeMeters: number | null): string {
  if (!finite(altitudeMeters)) return '---';
  const level = Math.max(0, Math.round(altitudeMeters / METERS_PER_FOOT / 100));
  return String(level).padStart(3, '0');
}

export function formatVectorTip(
  distanceNm: number,
  minutes: number,
  unit: DistanceUnit,
): string {
  const distance = unit === 'km' ? distanceNm * NM_TO_KM : distanceNm * NM_TO_MILES;
  const text = distance >= 100 ? String(Math.round(distance)) : distance.toFixed(1);
  return `${minutes} min · ${text} ${unit}`;
}

export function buildTrackReadout(
  entity: ReadoutSource | null,
  coords: [number, number] | null,
  hasAltitude: boolean,
): TrackReadout | null {
  if (!entity || !coords) return null;
  const heading = [entity.true_track, entity.cog, entity.heading].find(finite) ?? null;
  const speedKnots = [entity.speed_knots, entity.sog].find(finite) ?? null;
  const altitudeMeters = hasAltitude && finite(entity.alt) ? entity.alt : null;
  if (heading === null && speedKnots === null && altitudeMeters === null) return null;
  return { lng: coords[0], lat: coords[1], heading, speedKnots, altitudeMeters };
}
