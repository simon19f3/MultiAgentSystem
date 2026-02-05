from backend.crew import crew


def run_cli_test():
    print("\n🚀 Running CrewAI in CLI test mode...\n")

    inputs = {
        "business_idea": "AI-powered resume screening platform for startups",
        "target_market": "Early-stage startups and HR teams in Africa",
        "budget": "$50,000 initial development and marketing budget"
    }

    result = crew.kickoff(inputs=inputs)

    print("\n" + "=" * 60)
    print("📄 FINAL BUSINESS PLAN OUTPUT")
    print("=" * 60 + "\n")
    print(result)
    print("\n✅ CrewAI CLI execution finished.\n")


if __name__ == "__main__":
    run_cli_test()
