"""Product Photo Prompt Formula generator."""

TEMPLATE = (
    "{product} on {surface}, {lighting}, {angle}, {background}, {mood}, "
    "ultra-detailed commercial product photography, sharp focus, no text, no hands"
)


def build_prompt(product, surface, lighting, angle, background, mood):
    return TEMPLATE.format(
        product=product, surface=surface, lighting=lighting,
        angle=angle, background=background, mood=mood,
    )


if __name__ == "__main__":
    print(build_prompt(
        "Matte black wireless earbuds", "wet slate",
        "soft window light from the left", "45-degree hero angle",
        "dark gradient background", "premium and calm",
    ))
