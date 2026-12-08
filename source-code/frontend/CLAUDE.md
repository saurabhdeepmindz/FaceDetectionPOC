# Front end

Commands: `node scripts/check-structure.mjs .` (structure checker; add it as `lint:structure` in `package.json` when the package is created).
Gotchas: page addresses live only in `src/constants/addressMap.ts` (rule F18); features are named by FRD module; browser tests in `tests/e2e`, screen-match tests in `tests/ux` (compare with the high-fidelity pages).
