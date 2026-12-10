/**
 * @file     src/features/platform-models/constants/models.constants.ts
 * @module   Platform models and parameters
 * @description
 *   The words of the Models and Parameters page.
 *   In plain words: one text set for the page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-04
 * @contract C-PLT05-01
 * @owasp    A01 A03
 */
export const MODELS_TEXT = {
  title: 'Models and Parameters',
  intro: 'The face models this platform runs and the default numbers that steer them. This page only shows; nothing here can be changed.',
  loading: 'Loading…',
  forbidden: 'Only platform administrators may open this page.',
  failed: 'The models and parameters could not be read.',
  retry: 'Try again',
  mode: { title: 'Running mode', real: 'Real models: faces are measured and compared by the models below.', stand_in: 'Stand-ins: no model looks at a face; results are made up for connection tests only.' },
  modelsTitle: 'Models',
  columns: { role: 'Job', name: 'Model', version: 'Version', licence: 'Licence', source: 'Source', sha: 'SHA-256 (first 16)' },
  parametersTitle: 'Default parameters',
  columnsParam: { name: 'Parameter', value: 'Value', meaning: 'What it does' },
} as const;
