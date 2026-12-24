# Repository maintenance brief

1. Read `PROJECT-CHARTER.md` and the latest `CHANGELOG.md` entry.
2. Work on a new branch. Never force-push. Do not change the repository’s visibility without asking the owner.
3. Edit topic content only in `03-curriculum/curriculum.json`.
4. Rebuild in this order: `build-visuals.py`, `build-docs.py`, `build-book.py`.
5. Run the three `validate-*.py` scripts. Do not merge a failure.
6. Look at every changed book page and diagram. Automatic checks cannot judge clarity.
7. Keep the atlas at exactly ten pages and 30 topics.
8. Update the version, the revision note and the changelog.
9. Never commit account numbers, passwords, keys or broker statements.
10. Report what was checked, what was not and what is still unknown.
