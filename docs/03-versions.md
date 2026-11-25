# 3. Versions

Versions let you keep every draft and edition of your book without overwriting
anything. Think of them as labeled snapshots.

## Option A: Commits (every save)

Every time you upload or edit a file on GitHub, you write a commit message. GitHub
saves a snapshot. You can look back at any earlier snapshot and see exactly what
changed.

To see history:

1. Open your repo.
2. Click the **commits** link (next to the branch name, above the file list).
3. Click any commit to see what changed and when.

Commit messages are your notes to future you. Write something short and clear:

- `Add chapter 1 draft`
- `Fix typos in chapter 3`
- `Update cover image`

## Option B: Tags (labeled versions)

Use tags for big milestones, like "First draft done" or "Version 1.0 published."

### Create a tag

1. Open your repo.
2. Click the **Code** button, then the **Tags** tab (or choose **Releases**
   from the right sidebar, then **Draft a new release**).
3. Choose **Create a new tag**.
4. **Tag version**: type something like `v1.0` or `first-draft`.
5. **Target**: leave it on `main` (your current files).
6. Click **Create tag**.

## Option C: Releases (shareable downloads)

A release is a tag with notes and downloadable files — perfect for sending a
finished book to readers.

### Create a release

1. Open your repo.
2. On the right side, click **Releases**, then **Draft a new release**.
3. **Tag version**: pick or create a tag, like `v1.0`.
4. **Release title**: write something friendly, like "Version 1.0 — First
   Edition".
5. **Describe this release**: write what changed, like "First complete draft of
   The Massive AI Manual. Includes chapters 1–12 and the cover."
6. Under **Attach binaries by dropping files**, upload your finished book file
   (for example, the PDF).
7. Choose **This is the latest release** if it is.
8. Click **Publish release**.

Readers can now download your book from the release page. Older releases stay
available forever.

## Recommended version plan for authors

| Stage | Tag | What to do |
|-------|-----|------------|
| First draft | `v0.1-draft` | Upload manuscript, tag it |
| Beta readers | `v0.5-beta` | Incorporate feedback, tag again |
| First edition | `v1.0` | Publish a release with the PDF |
| Second edition | `v2.0` | Add new chapters, publish another release |

Old versions never disappear. You can always download an earlier release or look
at an earlier commit.
