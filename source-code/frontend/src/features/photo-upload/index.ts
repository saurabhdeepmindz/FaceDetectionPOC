/**
 * @file     src/features/photo-upload/index.ts
 * @module   Photo upload
 * @description
 *   Public exports of the photo-upload feature.
 *   In plain words: the only file other features and pages may import from.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-03
 * @contract C-TEN03-01
 */
export { PhotoUploadRoute } from './components/PhotoUploadRoute';
export type { PhotoUploadRouteProps } from './components/PhotoUploadRoute';
export { PHOTO_UPLOAD_PATH } from './constants/photo-upload.constants';
