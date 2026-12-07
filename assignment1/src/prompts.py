ALLOWED_CONFLICT_TYPES = [
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information",
]

ZERO_SHOT_PROMPT = """You are an expert scientific reviewer comparing two research papers that address the same research question.
Identify the scientific conflict between Paper A and Paper B and return ONLY valid JSON matching this schema:
{
  "conflicting_claim": "the main claim on which the papers disagree",
  "conflict_type": "one of: contradictory_results | methodological_disagreement | replication_failure | definition_scope_mismatch | effect_size_disagreement | outdated_information",
  "explanation": "two to four sentences explaining the disagreement"
}

Paper A:
{paper_a_text}

Paper B:
{paper_b_text}
"""

STRUCTURED_FEW_SHOT_PROMPT = """You are an expert scientific reviewer classifying disagreements between two research papers.
Follow these steps internally before generating your final JSON:
1. Extract Paper A's core empirical claim and evaluation setup.
2. Extract Paper B's core empirical claim and evaluation setup.
3. Determine whether the disagreement is caused by:
   - contradictory_results: opposing findings on the exact same question/setup
   - methodological_disagreement: differences in evaluation protocols, tests, or experimental setups
   - replication_failure: a study fails to reproduce claimed gains when tested against stronger/simpler baselines
   - definition_scope_mismatch: apparent conflict arises from metric definitions, thresholds, populations, or conditions
   - effect_size_disagreement: same direction of effect, substantially different magnitude
   - outdated_information: newer evidence supersedes an earlier claim

Worked Example:
Paper A: "Method X improves image classification accuracy by 8% over ResNet-50 on ImageNet."
Paper B: "When tuning ResNet-50 with standard modern training recipes, Method X shows 0.1% difference, within noise."
Output:
{
  "conflicting_claim": "Method X provides substantial accuracy gains over ResNet-50 on ImageNet.",
  "conflict_type": "replication_failure",
  "explanation": "Paper A reports an 8% accuracy gain for Method X over ResNet-50, whereas Paper B fails to reproduce this improvement once the ResNet-50 baseline is properly tuned. The apparent gain in Paper A was driven by an under-tuned baseline rather than the proposed method."
}

Now analyze the following pair and return ONLY valid JSON with keys "conflicting_claim", "conflict_type", and "explanation" (2 to 4 sentences):

Paper A:
{paper_a_text}

Paper B:
{paper_b_text}
"""

STRATEGIES = {
    "zero_shot": ZERO_SHOT_PROMPT,
    "structured_few_shot": STRUCTURED_FEW_SHOT_PROMPT,
}
