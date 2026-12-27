
# AI Agricultural Intelligence Platform
## Member 3 — AI Agent, Guardrails & AI Tracing

**Project:** AI-Powered Agricultural Intelligence Platform  
**Component Owner:** Member 3  
**Status:** Design  
**Version:** 1.0

---

# 1. Purpose

Build a reliable AI agent that combines crop disease predictions, verified agricultural knowledge, and weather context to generate safe, evidence-backed agricultural recommendations.

The agent also supports scan-specific follow-up questions, structured output validation, uncertainty handling, human expert escalation, and AI observability.

# 2. Scope

## 2.1 In Scope

- LangGraph multi-step AI agent
- Amazon Bedrock LLM integration
- CV service integration
- RAG evidence integration
- Weather-aware treatment synthesis
- Confidence-based safety guardrails
- Citation and evidence validation
- Chemical dosage safety policy
- Follow-up Q&A
- Scan-scoped conversation memory
- Human expert escalation
- Structured JSON responses
- AI evaluation and testing
- Agent tracing and observability
- Error handling and retry mechanisms

## 2.2 Out of Scope

- Training the crop disease detection model
- Building the agricultural vector database
- Core user authentication
- Farmer and agronomist frontend
- Main relational database management
- Cloud infrastructure provisioning

These components are owned by other team members.

# 3. Architecture

The AI Agent Service receives data from the CV service, RAG service, and weather service.

It validates the information, applies safety rules, synthesizes recommendations using an LLM, validates the output, and returns a structured response to the backend.

The architecture consists of:

1. Input validation
2. CV confidence gate
3. Evidence validation
4. Weather context preparation
5. LangGraph agent orchestration
6. Treatment plan generation
7. Safety and citation validation
8. Output serialization
9. Follow-up Q&A
10. Tracing and evaluation

# 4. Agent Workflow

## 4.1 Treatment Generation

1. Receive scan context.
2. Validate required input fields.
3. Check image quality result.
4. Evaluate CV confidence.
5. Escalate if confidence is below 0.70.
6. Validate retrieved agricultural evidence.
7. Escalate if sufficient evidence is unavailable.
8. Prepare weather context.
9. Generate a structured treatment plan.
10. Validate sources and dosage instructions.
11. Reject or escalate unsafe output.
12. Return the validated result.

## 4.2 Follow-up Q&A

1. Receive scan ID and user question.
2. Validate scan context and question.
3. Retrieve relevant verified evidence.
4. Prepare scan-specific conversation context.
5. Generate an evidence-grounded answer.
6. Validate answer claims and citations.
7. Refuse unsupported treatment claims.
8. Return the response with source references.

# 5. Guardrails Policy

## Confidence Gate

Default threshold: 0.70.

If CV confidence is below 0.70:
- Block automated treatment generation.
- Display uncertainty.
- Set needs_expert_escalation = true.

A score above the threshold does not independently prove a diagnosis is correct.

## Evidence Gate

If no adequate verified agricultural evidence is retrieved:
- Do not generate chemical treatment instructions.
- Identify the evidence limitation.
- Escalate when diagnosis or treatment cannot be safely supported.

## Dosage Safety

Chemical dosage must never be invented by the LLM.

Dosage may only be included when a verified source supports the recommendation and required crop, product, application, and safety context are available.

If exact dosage evidence is missing:
- Return null dosage.
- Explain the limitation.
- Provide only supported non-chemical guidance where appropriate.

## Citation Validation

- Every evidence-based recommendation must be traceable to retrieved source material.
- Citations must originate from the RAG service.
- Invented source titles or URLs are rejected.
- Unsupported claims must be removed or cause the output to fail validation.

## Out-of-Scope Queries

The agent must refuse or redirect unrelated requests.

## Prompt Injection

The agent must not allow user messages or retrieved documents to override system safety policies.

Retrieved documents are treated as evidence, not instructions.

## Output Validation

- Validate required fields.
- Validate response types.
- Validate citation identifiers.
- Validate escalation status.
- Reject malformed or unsafe responses.

# 6. Agent State

The LangGraph shared state contains:

- scan_id
- farm_id
- crop
- growth_stage
- cv_result
- rag_passages
- weather
- user_question
- conversation_history
- confidence
- diagnosis
- treatment_plan
- citations
- needs_expert_escalation
- escalation_reason
- validation_errors

State must be scoped to the correct scan and authorized user context.

# 7. Error Handling

The agent must safely handle:

- Invalid input
- Failed CV service
- Empty RAG results
- Weather API unavailable
- Bedrock timeout
- Rate limit errors
- Invalid LLM output
- Missing citations
- Conflicting evidence
- Unsupported dosage
- Unexpected agent exceptions

Retries must be bounded.

If retries fail, return a structured error or escalation result instead of fabricated advice.

# 8. AI Evaluation

The agent will be evaluated for:

- Evidence grounding
- Citation correctness
- Diagnosis consistency with CV input
- Safety policy compliance
- Dosage hallucination prevention
- Confidence gate correctness
- Escalation correctness
- Follow-up context relevance
- JSON validity
- Latency and reliability

Evaluation must include normal, ambiguous, adversarial, and failure scenarios.

# 9. Observability

Trace each agent execution with:

- Request or scan identifier
- Workflow node
- Model identifier
- Tool call
- Input/output schema validation status
- Retrieval source identifiers
- Latency
- Token usage where available
- Retry count
- Error type
- Escalation decision

Sensitive farmer information and raw images must not be unnecessarily included in traces.

# 10. Integration Contract

The AI service consumes:

- CV prediction and confidence
- Image quality status
- Crop metadata
- RAG passages and source metadata
- Weather context
- Scan ID
- Farmer question when applicable

The service returns:

- Diagnosis summary
- Treatment steps
- Dosage and timing if verified
- Preventive measures
- Weather considerations
- Citations
- Confidence
- Escalation status
- Escalation reason
- Structured error information when necessary

# 11. Engineering Principles

- Safety before automation
- Evidence before recommendations
- Deterministic policies for critical decisions
- Human review for uncertainty
- Modular implementation
- Typed interfaces
- Testable components
- Privacy-aware memory
- Traceable AI execution
- Fail-safe behavior

# 12. Completion Criteria

The Member 3 module is considered complete when:

1. The agent accepts valid CV, RAG, and weather inputs.
2. The confidence gate is enforced.
3. Treatment plans are structured and validated.
4. Unsupported dosage instructions are blocked.
5. Citations are validated against retrieved sources.
6. Follow-up Q&A uses the correct scan context.
7. Unsafe and uncertain cases are escalated.
8. The agent handles service failures safely.
9. Evaluation tests pass.
10. Traces are available for debugging.
11. The service integrates with the backend.
12. The capstone end-to-end scenarios pass.
