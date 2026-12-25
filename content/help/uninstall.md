---
title: Uninstall
description: Remove the app, its data, or both.
weight: 3
---
## Remove everything

1. In Groat, go to **Settings > Delete all data** and confirm. This removes your saved keys, models, reports, dashboards and history, then quits.
2. Drag Groat from Applications to the Trash. If you used Homebrew, run this instead, with the name you installed:

```
brew uninstall --cask --zap groat@beta
```

Do step 1 first. Homebrew cannot remove API keys from your Keychain.

## Remove the app but keep your data

Drag it to the Trash, or run the command above without `--zap`. If you install Groat again, it picks up where you left off.

## Only free up space

Delete AI models you no longer use in **Settings > AI models on this Mac**. They take up far more room than anything else.

## If the app no longer opens

Delete this folder in Finder. Press `⇧⌘G` and paste the path:

```
~/Library/Application Support/Groat
```

To remove saved API keys, open Keychain Access, search for `io.jaypr.groat.keys` and delete what it finds.
