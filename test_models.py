import time
from kotobaAI.llm import get_llm

## This is Day03's progress for comparing 2 cloud models

models = {
    "Large Model": "openai/gpt-oss-120b",
    "Small Model": "openai/gpt-oss-20b"
}


experiments = {
    "Patient Teacher":
        "You are a patient teacher. Explain concepts slowly using simple English in 3 to 4 lines and beginner-friendly examples.",

    "Strict Examiner":
        "You are a strict examiner. Give precise, formal and direct answers in 3 - 4 lines. Avoid unnecessary explanations.",

    "Cricket Friend":
        "You are a friendly person who explains every concept using cricket examples. Keep the explanation fun and easy to understand in 3 - 4 lines."
}


question = "Explain what an AI Agent is in simple English."


results = []


for model_label, model_name in models.items():

    print("\n" + "=" * 60)
    print(f"MODEL: {model_label} ({model_name})")
    print("=" * 60)

    llm = get_llm(
        temperature=0,
        model_name=model_name
    )

    for role, system_message in experiments.items():

        print("\n" + "-" * 50)
        print(f"PERSONALITY: {role}")
        print("-" * 50)

        start_time = time.perf_counter()

        try:
            response = llm.invoke([
                ("system", system_message),
                ("human", question)
            ])

            end_time = time.perf_counter()

            elapsed_time = end_time - start_time

            print("\nResponse:")
            print(response.content)

            print(f"\nResponse Time: {elapsed_time:.2f} seconds")

            results.append({
                "model": model_label,
                "role": role,
                "time": elapsed_time,
                "response": response.content
            })

        except Exception as error:
            print(f"Error: {error}")


# Print summary
print("\n\n" + "=" * 60)
print("DAY 3 MODEL COMPARISON SUMMARY")
print("=" * 60)

for result in results:
    print(
        f"{result['model']} | "
        f"{result['role']} | "
        f"{result['time']:.2f} seconds"
    )

print(f"\nSuccessful experiments: {len(results)} / 6")
