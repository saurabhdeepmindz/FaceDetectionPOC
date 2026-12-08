/**
 * @file     eslint.config.mjs
 * @module   Front-end tooling
 * @description
 *   ESLint rules of the security baseline: no `dangerouslySetInnerHTML`, no `innerHTML` or `outerHTML`,
 *   no `eval` or `new Function`. Used when ESLint is added to the project; until then `npm run lint`
 *   (scripts/lint-unsafe-html.mjs) enforces the same three rules with no extra package.
 *   In plain words: user text can only reach the page as text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-03
 */
export default [
  { ignores: ['node_modules/**', '.next/**', 'test-results/**'] },
  {
    files: ['src/**/*.{js,jsx,ts,tsx}'],
    ignores: ['**/*.test.*', '**/*.spec.*'],
    rules: {
      'no-eval': 'error',
      'no-implied-eval': 'error',
      'no-new-func': 'error',
      'no-restricted-properties': [
        'error',
        { property: 'innerHTML', message: 'Use SafeText: text is shown as text.' },
        { property: 'outerHTML', message: 'Use SafeText: text is shown as text.' },
        { property: 'insertAdjacentHTML', message: 'Use SafeText: text is shown as text.' },
      ],
      'no-restricted-syntax': [
        'error',
        {
          selector: "JSXAttribute[name.name='dangerouslySetInnerHTML']",
          message: 'dangerouslySetInnerHTML is not allowed (AC-SEC-PLT-14).',
        },
      ],
    },
  },
];
