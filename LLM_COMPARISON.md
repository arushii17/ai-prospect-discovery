# LLM Provider Comparison – Prospect Discovery API

**Project:** AI-Powered Multi-Platform Prospect Discovery API  
**Research date:** 26 November 2026  
**Currency:** USD  
**Purpose:** Evaluate LLM providers for natural-language query analysis, structured information extraction, and classification.

---

## 1. Objective

The Prospect Discovery API accepts natural-language queries such as:

- Football lovers in Washington DC in USA
- Startup founders in London UK
- Restaurant owners in Dubai UAE

The LLM analyzes each query and extracts four fields:

- `audience`: The target people or businesses.
- `interest`: Their relevant interests, activities, or business domain.
- `location`: The requested geographical location, or null if not specified.
- `target_type`: `individual`, `business`, or `both`.

The ideal model should provide accurate classification, valid structured JSON, low response latency, and reasonable API costs.

## 2. Models selected for comparison

Three providers and their models have been shortlisted:

| Provider | Model | API model ID |
|---|---|---|
| OpenAI | GPT-6 Luna | `gpt-6-luna` |
| Google | Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite` |
| Anthropic | Claude Haiku 5.5 | `claude-haiku-5-5` |

These models are candidates for lightweight tasks such as classification, extraction, and query understanding.

## 3. API pricing comparison

Standard paid API pricing per one million tokens, based on the providers' published pricing pages as of the research date:

| Provider | Model | Input price | Output price |
|---|---|---:|---:|
| OpenAI | GPT-6 Luna | $0.05 | $0.25 |
| Google | Gemini 3.1 Flash-Lite | $0.25 | $1.50 |
| Anthropic | Claude Haiku 5.5 | $0.10 | $0.50 |

**Pricing notes:**

- Prices are in USD per one million tokens.
- These are standard paid API rates, not subscription prices.
- Google offers a free tier for eligible models, subject to usage limits and separate data-use terms.
- The comparison excludes batch pricing, prompt caching, and other optional pricing modes.
- Pricing and model availability may change. Recheck official documentation before production deployment.

### Official pricing references

- OpenAI: https://developers.openai.com/api/docs/pricing
- Google: https://ai.google.dev/gemini-api/docs/pricing
- Anthropic: https://platform.claude.com/docs/en/about-claude/pricing

## 4. Estimated cost per request

For a consistent comparison, assume one query-analysis request consumes:

- Input: 1,000 tokens
- Output: 200 tokens

Formula:

`Request Cost = (Input Tokens × Input Rate / 1,000,000) + (Output Tokens × Output Rate / 1,000,000)`

### OpenAI – GPT-6 Luna

Input cost:

`1000 × 0.05 / 1000000 = $0.00005`

Output cost:

`200 × 0.25 / 1000000 = $0.00005`

Total estimated cost: **$0.00010 per request**

### Google – Gemini 3.1 Flash-Lite

Input cost:

`1000 × 0.25 / 1000000 = $0.00025`

Output cost:

`200 × 1.50 / 1000000 = $0.00030`

Total estimated cost: **$0.00055 per request**

### Anthropic – Claude Haiku 5.5

Input cost:

`1000 × 0.10 / 1000000 = $0.00010`

Output cost:

`200 × 0.50 / 1000000 = $0.00010`

Total estimated cost: **$0.00020 per request**

### Cost summary

| Model | Cost per request | Cost for 1,000 requests |
|---|---:|---:|
| GPT-6 Luna | $0.00010 | $0.10 |
| Gemini 3.1 Flash-Lite | $0.00055 | $0.55 |
| Claude Haiku 5.5 | $0.00020 | $0.20 |

These are illustrative estimates, not measured usage. Actual costs depend on prompt length, output length, tokenization, and provider billing rules.

The calculation excludes Tavily search charges, hosting, network costs, and any additional API calls.

## 5. Functional comparison

| Evaluation factor | OpenAI | Google | Anthropic |
|---|---|---|---|
| Natural-language understanding | To be benchmarked | To be benchmarked | To be benchmarked |
| Structured JSON output | Supported | Supported | Supported |
| Response latency | Not measured | Not measured | Not measured |
| Classification accuracy | Not measured | Not measured | Not measured |
| Cost efficiency | Lowest estimated cost | Highest estimated cost | Moderate estimated cost |
| Context window | Verify model documentation | Verify model documentation | Verify model documentation |

**Important:** This is a technical capability and pricing comparison. The three providers have not yet been benchmarked inside this project. No measured accuracy or latency ranking is claimed.

## 6. Proposed benchmarking methodology

All three models should receive the same five test queries:

1. Football lovers in Washington DC in USA
2. Digital marketing agency owners in New York USA
3. Startup founders in London UK
4. Cricket lovers in Ahmedabad India
5. Restaurant owners in Dubai UAE

Each model should receive identical instructions and be asked to return the same JSON structure.

### Expected output example

```json
{
  "audience": "Startup founders",
  "interest": "Startups",
  "location": "London, UK",
  "target_type": "individual"
}
```

### Evaluation metrics

| Metric | Measurement |
|---|---|
| Accuracy | Correctly extracted fields compared with expected output |
| Latency | Time taken from API request to completed response |
| JSON validity | Whether the response can be parsed as JSON |
| Schema validity | Whether all required fields and allowed values are present |
| Token consumption | Actual input and output tokens reported by the API |
| Cost | Calculated from actual token consumption and published rates |

For accuracy, each of the four fields should be evaluated separately.

This helps identify whether a model struggles with audience identification, location normalization, interest extraction, or target-type classification.

## 7. Recommendation

GPT-6 Luna has the lowest estimated standard token cost among the three shortlisted models based on the assumptions in this comparison.

Claude Haiku 5.5 is another economical candidate, particularly for classification and extraction workloads.

Gemini 3.1 Flash-Lite is also suitable for lightweight data-processing tasks, although its estimated cost for the assumed request is higher.

The final model selection should depend on:

- Correct extraction of all four fields.
- Consistent JSON formatting.
- Response latency.
- Actual token consumption.
- Reliability across all five test queries.

A lower token price alone does not guarantee better performance.

## 8. Cost optimization strategies

The following techniques can reduce operational expenses:

1. **Caching:** Cache repeated natural-language queries to avoid unnecessary LLM calls.
2. **Concise prompts:** Remove redundant instructions while retaining classification rules.
3. **Structured output:** Request only the four required fields rather than lengthy explanations.
4. **Token monitoring:** Record actual input and output token usage.
5. **Model selection:** Use a lightweight model for straightforward extraction tasks.
6. **Avoid unnecessary calls:** Reuse query analysis for repeated normalized queries.
7. **Batch processing:** Consider batch APIs for workloads that do not require immediate responses.

## 9. Current project implementation

The current application uses:

- Backboard SDK for AI-powered query analysis.
- Tavily for public web search.
- FastAPI for the REST API.
- Pydantic for request and response validation.
- In-memory caching for repeated queries.

The three shortlisted models are included for research and comparison. They have not yet been integrated into the application or benchmarked against Backboard.

## 10. Conclusion

LLM selection for prospect discovery requires balancing cost, accuracy, response speed, and structured-output reliability.

A lightweight model is sufficient for the query-analysis stage, which extracts audience, interest, location, and target type.

However, the quality of prospect discovery also depends on public search results, profile extraction, evidence-based relevance filtering, location matching, and duplicate detection.

The recommended approach is to benchmark all three shortlisted providers using identical inputs before selecting a model for production use.

---

**Research sources:**

- OpenAI API Pricing: https://developers.openai.com/api/docs/pricing
- Google Gemini API Pricing: https://ai.google.dev/gemini-api/docs/pricing
- Anthropic API Pricing: https://platform.claude.com/docs/en/about-claude/pricing