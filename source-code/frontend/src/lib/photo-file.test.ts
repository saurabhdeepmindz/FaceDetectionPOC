/**
 * @file     src/lib/photo-file.test.ts
 * @module   Photo upload
 * @description
 *   Tests of the photo reader.
 *   In plain words: a JPEG and a PNG are read; a text file, an empty file and a file over 5 MB are refused before anything is sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-01
 * @contract C-TEN03-01
 */
import { describe, expect, it } from 'vitest';

import { MAX_PHOTO_BYTES, looksLikePhoto, readPhoto, readText, toBase64 } from './photo-file';

const JPEG = [0xff, 0xd8, 0xff, 0xe0, 1, 2, 3];
const PNG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 9];
const blob = (bytes: number[]) => new Blob([new Uint8Array(bytes)]);

describe('photo reader (TC-TEN03-005-J01)', () => {
  it('reads a JPEG and a PNG into plain base64', async () => {
    expect(await readPhoto(blob(JPEG))).toEqual({ kind: 'ok', base64: btoa(String.fromCharCode(...JPEG)) });
    expect((await readPhoto(blob(PNG))).kind).toBe('ok');
  });

  it('refuses a text file, an empty file and a GIF by their content, not their name', async () => {
    expect(await readPhoto(new File(['hello'], 'photo.jpg', { type: 'image/jpeg' }))).toEqual({ kind: 'not_a_photo' });
    expect(await readPhoto(blob([]))).toEqual({ kind: 'not_a_photo' });
    expect(await readPhoto(blob([0x47, 0x49, 0x46, 0x38, 0x39, 0x61]))).toEqual({ kind: 'not_a_photo' });
  });

  it('refuses a file over 5 MB without reading it', async () => {
    const big = { size: MAX_PHOTO_BYTES + 1 } as Blob;
    expect(await readPhoto(big)).toEqual({ kind: 'too_big' });
    expect((await readPhoto(new Blob([new Uint8Array(MAX_PHOTO_BYTES)]))).kind).not.toBe('too_big');
  });

  it('says unreadable when the file cannot be read', async () => {
    const broken = { size: 3, type: '' } as Blob;
    expect(await readPhoto(broken)).toEqual({ kind: 'unreadable' });
  });

  it('looksLikePhoto and toBase64 handle short and long input', () => {
    expect(looksLikePhoto(new Uint8Array([0xff, 0xd8]))).toBe(false);
    expect(toBase64(new Uint8Array(100000).fill(65)).length).toBe(Math.ceil(100000 / 3) * 4);
  });

  it('reads a text file and rejects one that cannot be read', async () => {
    expect(await readText(new Blob(['employee_id,name,group\nE1,Asha,Main']))).toBe('employee_id,name,group\nE1,Asha,Main');
    await expect(readText({} as Blob)).rejects.toBeDefined();
  });
});
