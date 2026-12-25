"""One-line ramen recipe entry for make.fun.

Champion threshold written before drafting: the line must name a
concrete broth with volume and temperature, fresh noodles with an
exact boil time, a measured tare, physical toppings, and exactly one
functional trick that changes the bowl's texture. Vague slogans,
a second trick, or any missing component fails the threshold.
The trick here is tempering an egg yolk with the tare and hot broth,
which turns a clear shoyu broth silky without a long tonkotsu cook.
"""

import os

ENTRY = (
    "Whisk 1 yolk into 30ml tare (20ml soy, 10ml mirin), temper slowly "
    "with 400ml 90°C chicken-kombu broth until silky, add 120g fresh "
    "noodles boiled 75 seconds, top chashu, halved ajitama, scallions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
