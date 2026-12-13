
def generate_ideas(topic, number=5):
    """Generate video ideas for a given topic."""

    ideas = []

    for i in range(number):
        ideas.append(
            f"{topic}: Idea de vídeo número {i + 1}"
        )

    return ideas


if __name__ == "__main__":
    topic = input("Introduce un tema para tu vídeo: ")

    for idea in generate_ideas(topic):
        print("🎬", idea)
