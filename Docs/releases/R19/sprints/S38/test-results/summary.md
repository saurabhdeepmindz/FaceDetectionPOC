# S38 summary (R19, EPIC-API-04: gate results and refusal codes)

Written for: the project team and the owner.

**Built (9 of 9 tasks):** the gate result and figures, and the refusal for every gate code: no face, too far, off centre, head turned, head tilted up or down, head tilted sideways (and the two-foreground-faces refusal, pulled forward from a later card).

**Results:** back end 2029 passed, 4 xfailed, 0 failed (+10). All gates pass; PostgreSQL 16 run 8 passed; dependency audit pass.

**Note:** the gate refusals share one base class (an extra file beside the seven in the LLD) so each code class is only its code; texts come from the one reply policy.
