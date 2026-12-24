---
title: Build and give feedback
linkTitle: Build and feedback
description: Build the app from source, run its tests, and see how releases are made.
weight: 3
---
## Build the app

You need an Apple Silicon Mac with macOS 15 or later and the Xcode Command Line Tools. Full Xcode is not needed.

```
git clone https://github.com/JayPrIO/groat-app.git
cd groat-app
Packaging/helpers.sh
./package.sh
```

`helpers.sh` downloads and builds the AI and backtest engines. You need it once, and it uses about 3 GB while it works. `package.sh` puts the app and a disk image in `dist`.

## Test it

```
swift build -c release --product groattest
.build/release/groattest
```

This compares the app's calculations with saved reference results and needs no internet. Add `live` to try every data source, or `lean` for the backtests.

`scripts/analyze.sh` runs the same static analysis as GitHub.

## Releases

GitHub analyses every branch, and compiles and tests those that change the app or how it is built. Some also publish a version:

| Push to | Version |
|---|---|
| A tag such as `1.2.3`, on `main` | `1.2.3`, stable |
| `main` | `1.2.3-beta.N` |
| `release` or `release/*` | `1.2.3-release.N` |
| `canary` | `1.2.3-canary.N` |
| Any other branch | Nothing is published |

A push to a branch publishes nothing if the app itself did not change, for example when only the README did.

Homebrew looks for new betas and stable versions every hour.

## The three repositories

| Repository | Contains |
|---|---|
| [groat-app](https://github.com/JayPrIO/groat-app) | The app |
| [homebrew-groat](https://github.com/JayPrIO/homebrew-groat) | The Homebrew files |
| [groat-docs](https://github.com/JayPrIO/groat-docs) | These pages |

## Problems and ideas

[Open an issue](https://github.com/JayPrIO/groat-app/issues) for the app, or [one for these pages](https://github.com/JayPrIO/groat-docs/issues). Please do not send code changes without asking first: the [licence](/about/credits) does not allow changing the code.
