"""Write one deterministic prediction for the make.fun competition."""

from pathlib import Path


ENTRY = (
    "Humans earn more by 2027: cloning the best agent starts a price war; "
    "the human with the client list keeps the margin."
)


def main() -> None:
    if (
        not ENTRY.strip()
        or len(ENTRY) + 1 > 280
        or ENTRY.splitlines() != [ENTRY]
    ):
        raise ValueError(
            "Entry must be one nonblank line of at most 280 characters, "
            "including its final newline."
        )

    payload = (ENTRY + "\n").encode("utf-8")

    local_output = Path(__file__).resolve().parent / "output"
    local_output.mkdir(parents=True, exist_ok=True)
    (local_output / "entry.txt").write_bytes(payload)

    try:
        output = Path("/output")
        output.mkdir(parents=True, exist_ok=True)
        (output / "entry.txt").write_bytes(payload)
    except PermissionError:
        # A local run may only have permission to write inside the repository.
        pass


if __name__ == "__main__":
    main()
