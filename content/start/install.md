---
title: Install Groat
linkTitle: Install
description: You need an Apple Silicon Mac with macOS 15 or later. Install with Homebrew or from a disk image.
weight: 1
---
## What you need

| | |
|---|---|
| Mac | Apple Silicon (M1 or later). Intel Macs are not supported |
| macOS | 15 (Sequoia) or later |
| Disk space | About 700 MB for the app. AI models are extra, from 7.7 GB each |
| Memory | Any amount for most of the app. 16 GB or more to run AI reports on the Mac itself |
| Internet | Needed for live prices. Saved results stay readable without it |

## With Homebrew

The beta is the newest build:

```
brew install --cask jayprio/groat/groat@beta
```

The stable version, once the first one is released:

```
brew install --cask jayprio/groat/groat
```

Only one of the two can be installed at a time.

## With a disk image

1. Open the [releases page](https://github.com/JayPrIO/groat-app/releases) and download the `.dmg` file from the version you want.
2. Open it and drag Groat to Applications.

Each release also has a `.sha256` file. To check your download against it, run this in the folder that has both files:

```
shasum -a 256 -c Groat-*.dmg.sha256
```

## The first launch

macOS will probably block the first launch, because Groat is not registered with Apple. You only need to do this once:

1. Open Groat from Applications. When macOS says it cannot check the app, click **Done**.
2. Open **System Settings**, then **Privacy & Security**.
3. Scroll down and click **Open Anyway**.

> [!NOTE]
> Only do this for a copy that came from the releases page or Homebrew. The warning exists because Apple has not checked the app, so where you got it matters.

## Which version to pick

| Version | Looks like | What it is |
|---|---|---|
| Stable | `1.2.3` | Tested and tagged for release |
| Release candidate | `1.2.3-release.1` | Nearly ready to become stable |
| Beta | `1.2.3-beta.4` | The latest finished work |
| Canary | `1.2.3-canary.2` | Experiments. Expect problems |

## Update

Groat does not update itself or check for updates. With Homebrew:

```
brew update && brew upgrade --cask groat@beta
```

With a disk image, download the new version and replace the app in Applications. Your settings and data are kept either way.
