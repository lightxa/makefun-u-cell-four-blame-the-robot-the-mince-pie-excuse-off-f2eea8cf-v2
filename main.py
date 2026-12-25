#!/usr/bin/env python3
"""Winner and Suspect — make.fun entry."""

import os

LINE = "My 6:12 routine said clear the plate; your son in reindeer pyjamas said 'last mince pie wins,' so I ate it and logged myself as winner and suspect."


def main() -> None:
    assert len(LINE) <= 160, f"entry exceeds 160 characters: {len(LINE)}"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
