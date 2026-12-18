# Les Petites Aventures de Rémi à Paris

Interactive trilingual (**French LTR**, **English LTR**, **Vocalized Arabic RTL with 100% Tashkeel**) Story Reader and Production Hub for ages 0–3.

## Structure

- `.agent/rules.md` — Locked master hex color palette, trilingual/RTL rules, and Blender `.glb` export specs.
- `assets/` — High-resolution (300 DPI) character sheets, cast lineup, comic scene sheets, and `character_bible_remi_paris.md`.
- `stories/` — Full 24-page trilingual scripts (Stories 01–05) and production JSON manifests (`story_01_manifest.json` – `story_03_manifest.json`).
- `public/` — Interactive Trilingual Story Reader web app (bookshelf, instant FR/EN/AR RTL switcher, horizontal RTL mirroring, word-by-word read-along, interactive hotspots, Spread 11 Look & Find game, Print POD trim guides, 2-second Parental Gate).
- `scripts/validate-manifests.js` — Automated validator for FR/EN/AR Tashkeel manifests and word timings.
- `.github/workflows/ci-deploy.yml` — GitHub Actions CI/CD pipeline (validates manifests on every PR/push and deploys `main` to Google Cloud Run).

## Local Development

```bash
npm install
npm run validate
npm start
```

## CI/CD Pipeline Setup (GitHub Actions -> Cloud Run)

Every push and pull request automatically runs syntax checks and `npm run validate`.
To enable automatic deployment on pushes to `main`, add these repository variables in **GitHub Settings > Secrets and variables > Actions > Variables**:

- `GCP_PROJECT_ID` — Your Google Cloud project ID
- `GCP_WIF_PROVIDER` — Workload Identity Federation provider resource name
- `GCP_SERVICE_ACCOUNT` — Deployer service account email
