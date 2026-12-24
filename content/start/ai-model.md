---
title: Choose an AI model
linkTitle: AI model
description: Only stock reports use AI. Run a model on your Mac for free, or use a cloud service with your own key.
weight: 4
---
You can skip this. Everything except [Reports](/using/reports) works without a model, and you can pick or change one at any time in **Settings**.

## On your Mac

Local models are free and private: the facts and the debate stay on your computer. The app suggests one that fits your memory.

| Model | Download | Memory | Notes |
|---|--:|--:|---|
| Gemma 4 E4B | 9.5 GB | 16 GB | Fastest: about 15 seconds a report |
| Gemma 4 12B | 7.7 GB | 16 GB | Smallest download, better wording: about 35 seconds |
| Gemma 4 26B | 16.2 GB | 32 GB | The best reasoning of those tested: about 25 seconds |
| GPT-OSS 20B | 13.8 GB | 24 GB | Careful but slow: 4 to 5 minutes |
| Qwen 3.6 35B | 22.6 GB | 48 GB | Largest. Not tested with Groat |

Times were measured on an M5 Max. Other Macs will be slower.

You can also type the name of any other model from [ollama.com](https://ollama.com/library). Groat runs them with a built-in copy of Ollama, so you do not need to install it. It keeps its own models, separate from any Ollama you already have.

If a download stops, start it again and it continues where it left off.

## In the cloud

**Settings > Cloud models** accepts Anthropic, OpenAI, or any service with an OpenAI-compatible address. You need your own API key, and that company bills you.

> [!NOTE]
> With a cloud model, the report's facts, headlines and debate are sent to that company. Your watchlists, settings and other keys are not.

Click **Test and use**. It sends one short question to check that the key and model name work.

## Two models for one report

Under **Which model does what**, you can let one model run the debate and another write and check the final page. For example, use a local model for the debate and a cloud model for the page.

## Free up the space

Models are by far the largest thing Groat stores. To remove one, go to **Settings > AI models on this Mac** and click **Delete** next to it. Reports you already have are kept.
