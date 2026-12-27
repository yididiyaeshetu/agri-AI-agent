from Tests.test_agent_workflow import make_input
from app.agent.workflow import run_agent

print("Starting Agricultural AI Agent...")
print("Calling LangGraph workflow with Qwen enabled...\n")

result = run_agent(make_input())

print("=" * 50)
print("AGRICULTURAL AI AGENT RESULT")
print("=" * 50)

print("Scan ID:", result.scan_id)
print("Status:", result.status)
print("Diagnosis:", result.diagnosis)
print("Confidence:", result.confidence)
print("\nExplanation:")
print(result.explanation)

print("\nRecommendations:")
for recommendation in result.recommendations:
    print("-", recommendation)

print("\nSources:")
for source in result.sources:
    print("-", source)

print("\nExpert Review Required:", result.needs_expert_review)
print("Warning:", result.warning)
print("=" * 50)