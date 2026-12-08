/**
 * @file     vitest.setup.ts
 * @module   Front-end tooling
 * @description  Removes what a test rendered after each test, so one test never sees the page of another.
 * @author   Project team
 * @version  0.1.0
 * @status   built
 */
import { cleanup } from '@testing-library/react';
import { afterEach } from 'vitest';

afterEach(() => cleanup());
