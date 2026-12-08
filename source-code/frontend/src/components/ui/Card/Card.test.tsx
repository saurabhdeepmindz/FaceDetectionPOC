/**
 * @file     src/components/ui/Card/Card.test.tsx
 * @module   Shared ui
 * @description
 *   Tests of Card.
 *   In plain words: body and footer.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-08
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { Card } from './Card';

describe('Card', () => {
  it('shows the children in the body (TC-LGN01-015-J03)', () => {
    const { container } = render(<Card><p>hi</p></Card>);
    expect(container.querySelector('section.card > .card-body')?.textContent).toBe('hi');
    expect(container.querySelector('.card-foot')).toBeNull();
  });

  it('shows the footer only when given (TC-LGN01-015-J03)', () => {
    render(<Card footer={<span>foot</span>}>x</Card>);
    expect(screen.getByText('foot').parentElement?.className).toBe('card-foot');
  });

  it('keeps markup in the children as text when it is text (TC-LGN01-015-E03)', () => {
    const { container } = render(<Card>{'<script>alert(1)</script>'}</Card>);
    expect(container.querySelector('script')).toBeNull();
  });
});
