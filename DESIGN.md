# Profile design

The profile follows [olusemre.dev](https://www.olusemre.dev): little text, a black line and a grey line, and the stickers of the site. Everything stands directly on the GitHub page, without boxes or tables.

`python scripts/render_opening.py` draws the headline (light, dark and phone) and one moving sticker for each project. The movement belongs to the project: the flywheel turns while it says HOLD STILL, the ball rocks on its plate. It stops for people who prefer less motion.

## Contribution calendar

`scripts/render_activity.py` draws `assets/contributions.svg` and its phone version from GitHub's own calendar. A workflow does this every day at 03:20 UTC.

- It reads only dates and daily counts. Names of private repositories, commit messages and file paths are never requested.
- If the private counts are switched off in the profile settings, `--require-private` stops the update and the last picture stays.
- Whiter squares mean more contributions that day.

```sh
python -m unittest discover -s tests
GH_TOKEN=... python scripts/render_activity.py --require-private
```
