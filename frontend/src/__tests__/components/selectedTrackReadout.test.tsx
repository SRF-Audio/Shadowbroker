import React from 'react';
import { cleanup, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

vi.mock('react-map-gl/maplibre', () => ({
  Marker: ({ children }: { children: React.ReactNode }) => <div>{children}</div>,
}));

import SelectedTrackReadout from '@/components/map/SelectedTrackReadout';
import { DISTANCE_UNIT_STORAGE_KEY } from '@/lib/distanceUnit';
import { VECTOR_TIP_STORAGE_KEY } from '@/lib/vectorTipPreference';

const readout = { lng: 4, lat: 52, heading: 87, speedKnots: 450, altitudeMeters: 10668 };
const tip = { lng: 5, lat: 52, distanceNm: 37.5, minutes: 5 };

beforeEach(() => localStorage.clear());
afterEach(cleanup);

describe('SelectedTrackReadout', () => {
  it('shows heading, speed in the global unit and flight level', () => {
    render(<SelectedTrackReadout readout={readout} tip={null} />);
    const block = screen.getByTestId('track-readout');
    expect(block.textContent).toContain('HDG 087');
    expect(block.textContent).toContain('SPD 518 mph');
    expect(block.textContent).toContain('ALT 350');
  });

  it('switches to metric when the global unit is km', () => {
    localStorage.setItem(DISTANCE_UNIT_STORAGE_KEY, 'km');
    render(<SelectedTrackReadout readout={readout} tip={tip} />);
    expect(screen.getByTestId('track-readout').textContent).toContain('SPD 833 km/h');
    expect(screen.getByTestId('vector-tip').textContent).toBe('5 min · 69.5 km');
  });

  it('leaves out altitude for ships', () => {
    render(<SelectedTrackReadout readout={{ ...readout, altitudeMeters: null }} tip={null} />);
    expect(screen.getByTestId('track-readout').textContent).not.toContain('ALT');
  });

  it('toggles the vector label and remembers the choice', () => {
    render(<SelectedTrackReadout readout={null} tip={tip} />);
    expect(screen.getByTestId('vector-tip').textContent).toBe('5 min · 43.2 mi');
    fireEvent.click(screen.getByTestId('vector-tip'));
    expect(screen.getByTestId('vector-tip').textContent).not.toContain('min');
    expect(localStorage.getItem(VECTOR_TIP_STORAGE_KEY)).toBe('off');
    fireEvent.click(screen.getByTestId('vector-tip'));
    expect(screen.getByTestId('vector-tip').textContent).toBe('5 min · 43.2 mi');
  });
});
