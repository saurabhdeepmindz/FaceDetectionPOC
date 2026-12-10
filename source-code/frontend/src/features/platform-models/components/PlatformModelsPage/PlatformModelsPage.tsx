/**
 * @file     src/features/platform-models/components/PlatformModelsPage/PlatformModelsPage.tsx
 * @module   Platform models and parameters
 * @description
 *   The Models and Parameters page.
 *   In plain words: draws the mode, the four models and the groups of default parameters as plain text; the page decides nothing.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-05
 * @contract C-PLT05-01
 * @owasp    A01 A03
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { SafeText } from '../../../../components/ui/SafeText';
import { MODELS_TEXT as T } from '../../constants/models.constants';
import type { ModelsState } from '../../hooks/useModelsView';

export interface PlatformModelsPageProps {
  state: ModelsState;
  onRetry: () => void;
}

/**
 * @class PlatformModelsPage
 * @story US-PLT05-001
 * @subtask ST-PLT05-001-FE-05
 * @contract C-PLT05-01
 * @owasp A01 A03
 * In plain words: read-only; every value from the server is drawn as text, never as markup.
 */
export function PlatformModelsPage({ state, onRetry }: PlatformModelsPageProps) {
  return (
    <section data-testid="platform-models">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{T.intro}</p>
      </div>
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="load-failed">
          {T.failed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' ? (
        <>
          <div className="card" data-testid="mode-card">
            <div className="card-body">
              <h2>{T.mode.title}</h2>
              <p data-testid="mode-text">{T.mode[state.view.mode]}</p>
            </div>
          </div>
          <div className="card" data-testid="models-card">
            <div className="card-body">
              <h2>{T.modelsTitle}</h2>
              <table>
                <thead>
                  <tr>
                    {Object.values(T.columns).map((c) => (
                      <th key={c}>{c}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {state.view.models.map((m) => (
                    <tr key={m.file} data-testid="model-row">
                      <td><SafeText value={m.role} max={200} /></td>
                      <td><SafeText value={m.name} max={100} /></td>
                      <td><SafeText value={m.version} max={100} /></td>
                      <td><SafeText value={m.licence} max={100} /></td>
                      <td><SafeText value={m.source} max={100} /></td>
                      <td><code>{m.sha256.slice(0, 16)}</code></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
          <h2>{T.parametersTitle}</h2>
          <p className="help" data-testid="models-note">{state.view.note}</p>
          {state.view.groups.map((g) => (
            <div className="card" key={g.title} data-testid="parameter-group">
              <div className="card-body">
                <h3>{g.title}</h3>
                <table>
                  <thead>
                    <tr>
                      {Object.values(T.columnsParam).map((c) => (
                        <th key={c}>{c}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {g.items.map((i) => (
                      <tr key={i.name} data-testid="parameter-row">
                        <td><SafeText value={i.name} max={100} /></td>
                        <td><SafeText value={String(i.value)} max={100} /></td>
                        <td><SafeText value={i.meaning} max={300} /></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          ))}
        </>
      ) : null}
    </section>
  );
}
