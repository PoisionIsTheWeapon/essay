import huggingface_hub
from hf import generate_response

def get_user_input(prompt, default=None, cast=str, condition=lambda x: True):
    try:
        value = cast(input(prompt).strip())
        if not condition(value):
            raise ValueError
        return value
    except:
        return default

def get_essay_details():
    print("\n=== AI Writing Assistant ===\n")

    topic = input("Essay topic: ").strip()
    essay_type = input("Essay type: ").strip()

    lengths = ["300 words", "900 words", "1200 words", "2000 words"]
    print("\nSelect essay length:")
    for i, l in enumerate(lengths, 1):
        print(f"{i}) {l}")

    length_idx = get_user_input("> ", default=1, cast=int, condition=lambda x: 1 <= x <= len(lengths))
    length = lengths[length_idx - 1]

    audience = input("Target audience: ").strip()

    temperature = get_user_input(
        "Temperature (0.1–0.7): ",
        default=0.3,
        cast=float,
        condition=lambda x: 0 <= x <= 1
    )

    mode = get_user_input(
        "\nBody format:\n1) Full draft\n2) Step-by-step\n> ",
        default=1,
        cast=int,
        condition=lambda x: x in [1, 2]
    )

    return {
        "topic": topic,
        "essay_type": essay_type,
        "length": length,
        "audience": audience,
        "temperature": temperature,
        "mode": mode
    }

def generate_section(prompt, temp):
    return generate_response(prompt, temperature=temp, max_tokens=1024)

def generate_essay(details):
    print("\n=== Generating Essay ===\n")

    intro = generate_section(
        f"Write an introduction for a {details['essay_type']} essay about {details['topic']} ({details['length']}) for {details['audience']}.",
        details["temperature"]
    )
    print("\n--- Introduction ---\n", intro)

    if details["mode"] == 1:
        body_prompt = f"Write a full body for an essay on {details['topic']} for {details['audience']}."
    else:
        body_prompt = f"Write step-by-step arguments with evidence for an essay on {details['topic']}."

    body = generate_section(body_prompt, details["temperature"])
    print("\n--- Body ---\n", body)

    conclusion = generate_section(
        f"Write a conclusion for a {details['essay_type']} essay about {details['topic']} for {details['audience']}.",
        details["temperature"]
    )
    print("\n--- Conclusion ---\n", conclusion)

def feedback():
    rating = get_user_input("\nRate the essay (1–5): ", default=3, cast=int, condition=lambda x: 1 <= x <= 5)

    if rating < 5:
        fb = input("Feedback: ").strip()
        print(f"\nFeedback noted: {fb}")
    else:
        print("\nDone.")

def main():
    print("Welcome to the AI Writing Assistant!")

    details = get_essay_details()

    if not details["topic"] or not details["essay_type"]:
        print("Topic and essay type are required.")
        return

    generate_essay(details)
    feedback()

if __name__ == "__main__":
    main()