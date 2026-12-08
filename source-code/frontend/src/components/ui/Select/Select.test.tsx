/**
 * @file     src/components/ui/Select/Select.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of Select.
 *   In plain words: label, options, change, error and help.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-06
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { Select } from './Select';

const OPTIONS = [
  { value: 'cloud_hosted', label: 'Cloud-hosted' },
  { value: 'on_premise', label: 'On-premise' },
];

describe('Select', () => {
  it('shows the label with the required mark and the chosen option (TC-PLT01-010-J01)', () => {
    render(<Select label="Deployment type" required value="on_premise" options={OPTIONS} onChange={vi.fn()} />);
    const field = screen.getByLabelText(/Deployment type/) as HTMLSelectElement;
    expect(field.value).toBe('on_premise');
    expect(screen.getAllByRole('option').map((o) => o.textContent)).toEqual(['Cloud-hosted', 'On-premise']);
    expect(document.querySelector('.req')?.textContent).toBe('*');
  });

  it('gives the chosen value to onChange (TC-PLT01-010-J02)', () => {
    const onChange = vi.fn();
    render(<Select label="Deployment type" value="cloud_hosted" options={OPTIONS} onChange={onChange} />);
    fireEvent.change(screen.getByLabelText(/Deployment type/), { target: { value: 'on_premise' } });
    expect(onChange).toHaveBeenCalledWith('on_premise');
  });

  it('ties the error and the help to the select and marks it invalid (TC-PLT01-010-E01)', () => {
    render(<Select label="Region" value="" options={[{ value: '', label: 'Choose' }]} onChange={vi.fn()} error="Choose a region." help="One region." />);
    const field = screen.getByLabelText(/Region/);
    expect(screen.getByRole('alert').textContent).toBe('Choose a region.');
    expect(field.getAttribute('aria-invalid')).toBe('true');
    expect(field.getAttribute('aria-describedby')?.split(' ')).toHaveLength(2);
    expect(document.querySelector('.field.invalid')).not.toBeNull();
  });

  it('can be switched off (TC-PLT01-010-E02)', () => {
    render(<Select label="Region" value="" options={OPTIONS} onChange={vi.fn()} disabled />);
    expect((screen.getByLabelText(/Region/) as HTMLSelectElement).disabled).toBe(true);
  });
});
