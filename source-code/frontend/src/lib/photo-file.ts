/**
 * @file     src/lib/photo-file.ts
 * @module   Photo upload
 * @description
 *   Reads a chosen picture file into plain base64 text, after a comfort check of its size and its first bytes.
 *   In plain words: only a JPEG or PNG up to 5 MB is read; the check is a convenience for the person, the server checks again; the picture is never kept after the call.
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
export const MAX_PHOTO_BYTES = 5 * 1024 * 1024;

export type PhotoRead = { kind: 'ok'; base64: string } | { kind: 'not_a_photo' } | { kind: 'too_big' } | { kind: 'unreadable' };

const startsWith = (bytes: Uint8Array, head: number[]): boolean => head.every((b, i) => bytes[i] === b);

/** True when the first bytes are those of a JPEG or a PNG (the type is read from the content, not from the name). */
export function looksLikePhoto(bytes: Uint8Array): boolean {
  return startsWith(bytes, [0xff, 0xd8, 0xff]) || startsWith(bytes, [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
}

export function toBase64(bytes: Uint8Array): string {
  let text = '';
  for (let i = 0; i < bytes.length; i += 0x8000) text += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(text);
}

function bytesOf(file: Blob): Promise<Uint8Array> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(new Uint8Array(reader.result as ArrayBuffer));
    reader.onerror = () => reject(reader.error);
    reader.readAsArrayBuffer(file);
  });
}

/**
 * @class readPhoto
 * @story US-TEN03-005
 * @subtask ST-TEN03-005-FE-01
 * In plain words: too big and not a picture are told apart before anything is sent; a file that cannot be read is `unreadable`.
 */
export async function readPhoto(file: Blob): Promise<PhotoRead> {
  if (file.size > MAX_PHOTO_BYTES) return { kind: 'too_big' };
  try {
    const bytes = await bytesOf(file);
    if (bytes.length === 0 || !looksLikePhoto(bytes)) return { kind: 'not_a_photo' };
    return { kind: 'ok', base64: toBase64(bytes) };
  } catch {
    return { kind: 'unreadable' };
  }
}

/** Reads a small text file (the CSV list) as text; rejects when it cannot be read. */
export function readText(file: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result ?? ''));
    reader.onerror = () => reject(reader.error);
    reader.readAsText(file);
  });
}
