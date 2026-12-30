# Current models and providers

Snapshot: **2026-12-30T02:49Z**. Source: live deployment of [brokechubb/Jakey](https://github.com/brokechubb/Jakey), its `config.py`, and the active service. No secrets are recorded here.

These are the settings proven working in production at snapshot time. They are the migration baseline for `jakey-agent`.

## Text and tool-calling

| Role | Provider | Model | Notes |
|---|---|---|---|
| Primary | Ollama Cloud, OpenAI-compatible | `deepseek-v4.1-flash` | Enabled; `https://ollama.com/v1/chat/completions`; 60s timeout |
| Fallback | OpenRouter | `minimax/minimax-m3.1-flash:free` | Enabled; used when primary fails or content filtering triggers |
| OpenRouter fallback chain | OpenRouter | `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3.5-lightning:free`, `poolside/laguna-s-2.1:free` | Tried in order; tool calls remapped to the first tool-capable model |

Routing behavior:

- Primary first, fallback on error/timeout/content filter.
- Content-filter retry: same primary model without tools, then uncensored fallback.
- Reasoning is disabled for configured models that return empty content.
- `FALLBACK_MODELS[0]` is the function-calling fallback.
- Tool schemas are filtered per message before the API call.

Limits: text API 10 requests/minute; user rate limit 5 requests per 30 seconds; 60s provider timeout.

## Vision

- `analyze_image` sends the image URL and prompt to OpenRouter using the `openai` model alias, 30s timeout.

## Image generation

- Pollinations image API, `flux` default model, no auth.
- 10 images/minute API limit.
- Arta credentials and client exist but are **not** on the active image path.

## Audio

- `edge-tts` for text-to-speech, default voice `en-US-AndrewNeural`.

## Search and crawling

- Search: local SearXNG at `http://localhost:8086`, engines `google,bing,duckduckgo,brave`, JSON results, top 7.
- Crawling: direct HTTP with `requests` + BeautifulSoup; 3,000-character cap.
- `EXA_API_KEY` is present but no current code path uses Exa.

## Data and finance APIs

- CoinMarketCap for crypto prices.
- yfinance for stocks.
- FatTips API at `http://localhost:3001` for wallet/tipping.
- Xenobia at loopback for moderation ledger.

## Migration note

`jakey-agent` defaults now mirror the working primary/fallback models. Keep this document updated when a model or provider changes, and re-run persona/refusal evaluation after any switch.
