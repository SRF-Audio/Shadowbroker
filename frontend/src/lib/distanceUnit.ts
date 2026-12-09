import { useCallback, useSyncExternalStore } from 'react';

export type DistanceUnit = 'mi' | 'km';

export const DISTANCE_UNIT_STORAGE_KEY = 'sb.distanceUnit';

const DEFAULT_UNIT: DistanceUnit = 'mi';
const listeners = new Set<() => void>();

const KM_PER_MILE = 1.609344;

export function unitToMiles(value: number, unit: DistanceUnit): number {
  return unit === 'km' ? value / KM_PER_MILE : value;
}

export function milesToUnit(miles: number, unit: DistanceUnit): number {
  return unit === 'km' ? miles * KM_PER_MILE : miles;
}

export const NEAR_ME_RADII: Record<DistanceUnit, number[]> = {
  mi: [50, 100, 500, 1000],
  km: [100, 250, 500, 1000],
};

function parseUnit(raw: string | null): DistanceUnit {
  return raw === 'km' || raw === 'mi' ? raw : DEFAULT_UNIT;
}

export function readDistanceUnit(): DistanceUnit {
  try {
    return parseUnit(window.localStorage.getItem(DISTANCE_UNIT_STORAGE_KEY));
  } catch {
    return DEFAULT_UNIT;
  }
}

export function writeDistanceUnit(unit: DistanceUnit): void {
  try {
    window.localStorage.setItem(DISTANCE_UNIT_STORAGE_KEY, unit);
  } catch {
    return;
  } finally {
    listeners.forEach((listener) => listener());
  }
}

function subscribe(listener: () => void): () => void {
  listeners.add(listener);
  const onStorage = (event: StorageEvent) => {
    if (event.key === DISTANCE_UNIT_STORAGE_KEY) listener();
  };
  window.addEventListener('storage', onStorage);
  return () => {
    listeners.delete(listener);
    window.removeEventListener('storage', onStorage);
  };
}

export function useDistanceUnit(): [DistanceUnit, () => void] {
  const unit = useSyncExternalStore(subscribe, readDistanceUnit, () => DEFAULT_UNIT);
  const toggle = useCallback(() => {
    writeDistanceUnit(readDistanceUnit() === 'mi' ? 'km' : 'mi');
  }, []);
  return [unit, toggle];
}
