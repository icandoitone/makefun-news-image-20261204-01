"""Entry for make.fun news-image-20261204: "The World in One Day".

The program copies the front-page image this repository holds
(entry.png) to the output path, so the run is deterministic and
needs no network. Only the Python standard library is used.

The image sums up Friday 4 December 2026: Russia's third straight
day of daytime strikes on Kyiv (the Oasis mall hit), Kim Jong Un
ending his first state visit to China, Nvidia chief Jensen Huang
grilled by the US Senate over AI chips reaching China, India's
parliament passing the women's-reservation bills, and the strongest
El Nino on record set to peak.
"""

import os
import shutil

IMAGE_NAME = "entry.png"
MAX_BYTES = 1_048_576  # the competition's 1 MiB limit


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    destination = os.path.join(output_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    # Guard: refuse to leave a truncated or oversized file behind.
    copied = os.path.getsize(destination)
    if copied != os.path.getsize(source) or copied > MAX_BYTES:
        os.remove(destination)
        raise SystemExit("entry.png failed its size check after copying")


if __name__ == "__main__":
    main()
