/**
 * @file     src/features/photo-upload/constants/photo-upload.constants.ts
 * @module   Photo upload
 * @description
 *   Paths and texts of the Employee Photo Upload page.
 *   In plain words: the words on the page; wording is suggested and goes to the customer to confirm.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005, US-TEN03-008
 * @subtask  ST-TEN03-005-FE-02
 * @contract C-TEN03-01
 */
export const PHOTO_UPLOAD_PATH = '/photo-upload';
export const EMPLOYEE_LIST_PATH = '/employees';
export const MAX_BULK_PHOTOS = 500;
/** About 35 MB of photos fit the 50 MB request limit once they are sent as text; the server decides again. */
export const MAX_BULK_BYTES = 35 * 1024 * 1024;
export const POLL_MS = 3000;
export const RESULT_LABEL: Record<string, string> = { pending: 'Waiting', accepted: 'Accepted', refused: 'Refused' };
export const JOB_STATE_LABEL: Record<string, string> = { queued: 'Waiting for the worker', running: 'Running', done: 'Finished', failed: 'Stopped' };

export const BULK_TEXT = {
  heading: 'Photos plus a list of employee ID, name and group',
  drop: 'Drop photos and the list here',
  limits: 'JPEG or PNG - up to 500 photos in one upload (T-D3) - the list holds employee ID, name and group',
  goLive: "Before go-live ABC supplies about 200 employees' pictures for the first measurement of accuracy (T-D7).",
  rule: 'The list is a CSV file with the columns employee_id, name and group. Each photo file is named after the employee ID, for example E-1001.jpg. The group is its name or its ID from Sites and Groups.',
  photos: 'Photos (JPEG or PNG)',
  list: 'List (CSV file)',
  chosen: (n: number) => `${n} photo${n === 1 ? '' : 's'} chosen`,
  tooMany: (n: number) => `Too many photos for one upload: ${n} chosen, 500 at most. Choose fewer and start again.`,
  tooBig: 'These photos are too large for one upload (35 MB at most). Choose fewer or smaller photos.',
  notPhotos: 'Some of the files are not JPEG or PNG pictures. Remove them and choose again.',
  noList: 'Choose the list file (CSV).',
  noPhotos: 'Choose at least one photo.',
  listUnreadable: 'The list file could not be read. Choose it again.',
  start: 'Start upload',
  starting: 'Starting…',
  outcomes: {
    invalid: 'The list or a photo is not in the right form. Check that the first line is employee_id,name,group and that each photo is named after an employee ID.',
    too_many: 'Too many photos for one upload (500 at most). Nothing was started.',
    too_large: 'The upload is too large. Choose fewer or smaller photos. Nothing was started.',
    forbidden: 'Only a tenant administrator may start an upload.',
    failed: 'Something went wrong. Nothing was started. You can try again.',
  } as Record<string, string>,
  progressTitle: (n: number) => `Bulk upload - ${n} photo${n === 1 ? '' : 's'}`,
  counts: (processed: number, total: number, accepted: number, refused: number) => `${processed} of ${total} checked - ${accepted} accepted - ${refused} refused`,
  waiting: 'The upload is waiting. Photo checking may be busy or switched off; it starts by itself when it is available.',
  stopped: 'The upload stopped. The rows below show what was done.',
  retryNote: 'The progress could not be read just now. The numbers shown are the last ones received.',
  retry: 'Try again',
  notFound: 'This upload was not found.',
  columns: { row: 'Row', id: 'Employee ID', name: 'Name', result: 'Result', reason: 'Reason' },
  newUpload: 'Start another upload',
} as const;

export const PHOTO_TEXT = {
  title: 'Employee Photo Upload',
  intro: 'Add one person with a photo so that the person can be recognised at the gates. The photo is checked and turned into a face record; the photo itself is not kept.',
  introViewer: 'Only a tenant administrator can add people or photos. You can read the Employee List.',
  tabOne: 'One employee',
  tabMany: 'Many employees',
  employeeId: 'Employee ID',
  employeeIdHelp: 'Letters, digits and . _ : @ - only, up to 64 characters.',
  name: 'Name',
  group: 'Group',
  groupPlaceholder: 'Choose a group',
  details: 'Custom details',
  detailsHelp: 'Optional, up to 500 characters.',
  photo: 'Photo (JPEG or PNG, up to 5 MB)',
  photoHelp: 'One clear photo of the face, facing the camera.',
  submit: 'Enrol employee',
  working: 'Enrolling…',
  noGroups: 'There is no active group yet. Add one in Sites and Groups first.',
  loadFailed: 'The groups could not be loaded.',
  retry: 'Try again',
  done: 'Enrolled. The person can now be recognised.',
  toList: 'Open the Employee List',
  photoProblems: {
    none: 'Choose a photo.',
    not_a_photo: 'This file is not a JPEG or PNG picture.',
    too_big: 'This photo is larger than 5 MB.',
    unreadable: 'This file could not be read. Choose it again.',
  } as Record<string, string>,
  outcomes: {
    invalid: 'Check the details. The employee ID, name and details must be plain text, and the group must be an active group.',
    duplicate: 'This employee ID already exists in this group.',
    photo_refused: 'The photo was not accepted. Nothing was saved. Take a new photo and choose it again; the details above are kept.',
    unavailable: 'Photo checking is not available right now. Nothing was saved. Try again later.',
    forbidden: 'Only a tenant administrator may add people.',
    failed: 'Something went wrong. Nothing was saved.',
  } as Record<string, string>,
} as const;
