#  Cost Analysis

## Model Used
Llama 3.3 70B via Groq API

---

##  Cost Per Request

- Average tokens per request: ~2000 tokens
- Cost: Free (Groq free tier)

---

##  Monthly Estimation

Assuming:
- 1000 requests per day
- 30 days usage

Total:
- 30,000 requests per month

Estimated Cost:
- Free (within Groq limits)
- Could be ~$5–$20 if scaled

---

##  Optimization Strategies

- Chunking reduces token usage
- Input validation avoids unnecessary calls
- Retry logic reduces failed requests
- Efficient prompts minimize token waste