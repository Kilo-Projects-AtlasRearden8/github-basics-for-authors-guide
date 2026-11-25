# 4. Publish a Free Website (GitHub Pages)

GitHub Pages turns your repository into a free website. Your book gets its own
home on the web — no hosting fees, no domain name required.

Your site address will be:
`https://yourusername.github.io/your-repo-name/`

## Step 1: Enable Pages

1. Open your repository on GitHub.
2. Click **Settings** (near the top of the repo page).
3. In the left sidebar, click **Pages**.
4. Under **Build and deployment → Source**, choose **Deploy from a branch**.
5. Under **Branch**, choose `main` and folder **/ (root)**.
6. Click **Save**.

## Step 2: Add a home page

Your site needs an `index.html` file in the repo. You can write a simple one
yourself, or use the ready-made one in this guide's `site/` folder.

To create it directly on GitHub:

1. In your repo, click **Add file → Create new file**.
2. Name it `index.html`.
3. Paste in your HTML (see the example below).
4. Commit directly to the `main` branch.

## Step 3: Wait and visit

GitHub takes a minute or two to build your site. Refresh the Pages section of
Settings — you will see a green link like:

```text
Your site is live at https://yourusername.github.io/your-repo-name/
```

Click it. Your book is now on the web.

### Minimal index.html example

```htmlhtml
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>The Massive AI Manual — by Dylan Asdale</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
</head>
<body>
  <h1>The Massive AI Manual</h1>
  <p>AI explained like a friend would. By Dylan Asdale, Asdale Dynamics, LLC.</p>
  <p><a href="releases">Download the latest release</a></p>
</body>
</html>
```

## Keep it going

- Add more pages (about the book, FAQ, contact) as more `.html` files.
- Link to your releases so readers can download the book.
- Update `index.html` whenever you publish a new edition.
