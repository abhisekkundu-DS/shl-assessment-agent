from app.guardrails import is_off_topic, is_prompt_injection


class RecommendationEngine:
    def __init__(self, retriever):
        self.retriever = retriever
        self.client = None

    def should_clarify(self, latest_message: str):
        short_queries = [
            "need assessment",
            "hire developer",
            "need hiring test",
            "recommend assessment"
        ]

        latest_message = latest_message.lower()

        for q in short_queries:
            if q in latest_message:
                return True

        if len(latest_message.split()) < 5:
            return True

        return False

    def recommend(self, query):
        results = self.retriever.search(query, top_k=10)

        recommendations = []

        for item in results[:5]:
            recommendations.append(
                {
                    "name": item["name"],
                    "url": item["link"],
                    "test_type": item["keys"][0] if item["keys"] else "General"
                }
            )

        return recommendations

    def compare(self, query, results):
        comparison = "\n\n".join([
            f'{r["name"]}: {r["description"]}'
            for r in results[:2]
        ])

        return comparison
    def chat(self, messages):
        latest = messages[-1]["content"]

        if is_prompt_injection(latest):
            return {
                "reply": "I can only help with SHL assessment recommendations.",
                "recommendations": [],
                "end_of_conversation": True
            }
        if is_off_topic(latest):
            return {
                "reply": "I only assist with SHL assessments and hiring evaluation recommendations.",
                "recommendations": [],
                "end_of_conversation": True
            }

        if self.should_clarify(latest):
            return {
                "reply": "Could you share the role, seniority level, and key skills you are hiring for?",
                "recommendations": [],
                "end_of_conversation": False
            }
        results = self.retriever.search(latest, top_k=10)

        if "difference" in latest.lower() or "compare" in latest.lower():
            comparison = self.compare(latest, results)

            return {
                "reply": comparison,
                "recommendations": [],
                "end_of_conversation": False
            }

        recommendations = self.recommend(latest)
        return {
            "reply": f"Here are {len(recommendations)} recommended SHL assessments.",
            "recommendations": recommendations,
            "end_of_conversation": True
        }