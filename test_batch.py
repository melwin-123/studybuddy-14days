from kotobaAI.chains import study_chain

#This was used to test the batch in all 3 levels with both explanation and study points 

topics = [
    {
        "topic": "Machine Learning",
        "level": "college"
    },
    {
        "topic": "Artificial Intelligence",
        "level": "college"
    },
    {
        "topic": "Neural Networks",
        "level": "college"
    }
]


responses = study_chain.batch(
    topics,
    config={"max_concurrency": 1}
)

for topic, response in zip(topics, responses):

    print("\n" + "=" * 60)
    print(f"TOPIC: {topic['topic']}")
    print("=" * 60)

    print(response)