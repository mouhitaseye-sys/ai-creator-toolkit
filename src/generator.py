
def generate_ideas(topic, number=5):
    """Generate creative video ideas for YouTube."""

    templates = [
        f"5 cosas sorprendentes sobre {topic}",
        f"Lo que nadie te cuenta sobre {topic}",
        f"¿Qué pasaría si {topic} desapareciera?",
        f"Los mayores misterios de {topic}",
        f"El lado desconocido de {topic}",
        f"Errores que debes evitar con {topic}",
        f"10 curiosidades de {topic}",
        f"La increíble historia detrás de {topic}",
    ]

    return templates[:number]


def main():
    print("\n🎬 AI CREATOR TOOLKIT")
    print("----------------------")

    topic = input("Introduce el tema de tu vídeo: ")

    if not topic.strip():
        print("Por favor, introduce un tema.")
        return

    ideas = generate_ideas(topic)

    print("\n💡 IDEAS PARA TUS VÍDEOS:\n")

    for index, idea in enumerate(ideas, start=1):
        print(f"{index}. {idea}")


if __name__ == "__main__":
    main()

