# Working on this project

## Set up

```bash
pip install -r requirements.txt
playwright install chromium
```

## Make a change

```bash
git switch -c fix/topic-12
# edit 03-curriculum/curriculum.json
python scripts/build-visuals.py
python scripts/build-docs.py
python scripts/build-book.py
python scripts/validate-curriculum.py
python scripts/validate-links.py
python scripts/validate-publication.py
```

Files that begin “Generated from curriculum.json” are overwritten by the build. Change the data, not those files.

## Commit messages

Say what changed and why: `Topic 12: clarify when a gap counts as filled`.

## Never commit

Passwords, keys, account numbers, broker statements or price data you are not licensed to share.
