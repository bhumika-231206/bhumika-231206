# Portfolio setup and maintenance

The profile embeds repository-backed graphics under docs/assets/. The daily refresh uses the repository GitHub token; it does not require a personal access token or an external dashboard service. If fetching data fails, the workflow does not commit any generated changes.

## Publish the portfolio

In this repository, open Settings → Pages, select Deploy from a branch, choose main and /docs, and save. After GitHub reports successful deployment, add the published URL to your profile website field and README. The expected project site URL is https://bhumika-231206.github.io/bhumika-231206/ (verify after deployment).

## Apply project social previews

Download the 1280 × 640 PNGs from docs/assets/: queueless-preview.png and compass-preview.png. In each corresponding project repository, open Settings → General → Social preview, upload its PNG, and save. Storing images in this repository does not activate GitHub's social preview metadata.

## Refresh and reproduce

Run the workflow manually in Actions, or run python scripts/refresh_profile.py --snapshot to regenerate the graphics offline from the stored snapshot. The tracker excludes PRs into repositories owned by this login. The public snapshot separates merged, open non-draft, draft and unmerged closed PRs; the calendar date and PR snapshot date are shown separately. The generated dashboard is docs/contributions.html; the template is scripts/dashboard_template.html. The curated contribution record remains independent. Stats may differ from GitHub's displayed calendar according to API visibility and date boundaries.

