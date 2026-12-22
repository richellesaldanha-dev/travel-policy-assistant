# 1. P.T.C.F. Framework (Persona, Task, Context, Format)
POLICY_SUMMARY_PTCF = """
Persona: You are a corporate travel policy compliance analyst.
Task: Summarize the key rules, limits, and exceptions from the policy excerpt below.
Context:
{policy_text}

Format: Return 3-5 concise bullet points. Do not add information that is not in the text.
"""

# 2. Few-Shot Prompting for Policy Classification
POLICY_CLASSIFICATION_FEW_SHOT = """
Classify the following company policy excerpt into one category:
[travel, airport, eligibility, expense, cancellation, approval].

Example 1:
Excerpt: "Employees must submit receipts within 7 business days."
Category: expense

Example 2:
Excerpt: "Late-night airport pickups after 10 PM require manager approval."
Category: airport

Example 3:
Excerpt: "Full-time employees are eligible for corporate ride credits."
Category: eligibility

Now classify this excerpt:
Excerpt: "{policy_text}"
Category:
"""

# 3. Structured Output Prompting (JSON)
POLICY_EXTRACTION_JSON = """
You are an HR Travel Operations Analyst.
Extract the key details from the policy excerpt below and return ONLY valid JSON with these keys:
- "policy_type": string
- "country": string ("India", "US", or "Global")
- "summary": one-sentence summary
- "requires_approval": boolean

Excerpt:
{policy_text}
"""