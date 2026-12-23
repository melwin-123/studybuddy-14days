# Day 3 – Open and Closed Models: Groq, Ollama and LangChain

## Objective

Understand the differences between open-weight and closed models, compare cloud-based LLMs, and explore the LangChain ecosystem.

## 1. Open-weight vs Closed Models

Open-weight models:
- Llama
- Gemma
- Mistral

Their model weights are available under their respective licences. They can be run locally or deployed on suitable infrastructure.

Closed models:
- GPT
- Gemini
- Claude

These are generally accessed through provider-hosted services and APIs. Their underlying model weights are not publicly available.

## 2. Ollama vs Groq

I considered running Ollama locally, but my laptop has only 4 GB RAM and already experiences performance issues.

Therefore, I followed the challenge's alternative and compared two cloud models using Groq.

- Ollama: Runs supported models locally.
- Groq: Provides cloud-based model inference through APIs.

## 3. Model Comparison Experiment

I compared two models:

- Large model: `openai/gpt-oss-120b`
- Small model: `openai/gpt-oss-20b`

Both models were tested with temperature 0 and the same three system-message personalities in "test_models.py".

Question: Explain what an AI Agent is in simple English.

### Response Time Results

| Model | Personality | Response Time |
|---|---|---:|
| GPT-OSS 120B | Patient Teacher | 4.66 seconds |
| GPT-OSS 20B | Patient Teacher | 1.10 seconds |
| GPT-OSS 120B | Strict Examiner | 0.77 seconds |
| GPT-OSS 20B | Strict Examiner | 0.46 seconds |
| GPT-OSS 120B | Cricket Friend | 0.61 seconds |
| GPT-OSS 20B | Cricket Friend | 0.65 seconds |

### Quality Scores

| Model | Patient Teacher | Strict Examiner | Cricket Friend | Average |
|---|---:|---:|---:|---:|
| GPT-OSS 120B | 5/5 | 5/5 | 4/5 | 4.67/5 |
| GPT-OSS 20B | 5/5 | 5/5 | 5/5 | 5/5 |

Scores are subjective evaluations based on clarity, accuracy, examples and following the system message.

### Observations

1. The smaller model was faster in two out of three experiments.
2. The larger model took noticeably longer for the Patient Teacher prompt.
3. Both models produced clear explanations.
4. Both followed the requested personalities.
5. The smaller model performed particularly well with the cricket analogy.

The smaller model had an average response time of approximately 0.74 seconds, compared with 2.01 seconds for the larger model.

These are single-run observations and not formal benchmarks.

## 4. Understanding the LangChain Ecosystem

- `langchain-core`: Provides fundamental abstractions and interfaces.
- `langchain`: Provides higher-level components for building LLM applications.
- `langchain-groq`: Integrates Groq models with LangChain.
- `langchain-ollama`: Integrates locally running Ollama models.
- LangGraph: Helps create stateful and multi-step AI agent workflows.
- LangSmith: Supports tracing, debugging and evaluating LLM applications.

## 5. Why LangChain Helps

LangChain provides a common interface for communicating with different language models.

By changing the model integration, we can switch between Groq and Ollama without rewriting the entire application.

For example:

```python
response = llm.invoke("Explain Hiragana.")
print(response.content)
```

The invocation method remains similar when switching compatible chat models.

## 6. Key Learnings

- Understood open-weight and closed models.
- Learned the difference between local and cloud inference.
- Compared two Groq models using identical prompts.
- Measured response times.
- Evaluated answer quality.
- Explored the LangChain ecosystem.
- Understood how model switching works through LangChain.

## Conclusion

Day 3 helped me understand that model selection involves more than choosing the largest model. Speed, answer quality, cost, context window and usage limits all matter.

I successfully completed six model experiments using Groq and learned how LangChain makes it easier to work with different LLM providers.