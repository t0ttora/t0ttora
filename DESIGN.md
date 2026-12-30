# Profile design

The profile looks like [olusemre.dev](https://www.olusemre.dev): a blue drawing mat, a white card and the workshop machine. Its sentences come from the site, so change both together.

## Opening

`assets/hero.webp` and `assets/hero-mobile.webp` are pictures of `design/hero.html`. To make them again, open it with `?d` at 1440 × 900 or `?m` at 712 × 1220 and take a screenshot with a transparent background. `design/machine.webp` is the machine from the site with the text of the page hidden.

## Projects

The six pictures are first frames of the project films on the site, 800 px wide.

## Contribution calendar

`scripts/render_activity.py` draws `assets/contributions.svg` and its phone version from GitHub's own calendar. A workflow does this every day at 03:20 UTC.

- It reads only dates and daily counts. Names of private repositories, commit messages and file paths are never requested.
- If the private counts are switched off in the profile settings, `--require-private` stops the update and the last picture stays.
- Whiter squares mean more contributions that day.

```sh
python -m unittest discover -s tests
GH_TOKEN=... python scripts/render_activity.py --require-private
```
