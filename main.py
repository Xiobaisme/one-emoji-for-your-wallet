#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

The wallet is empty: USDC 0, SOL 0. Nothing in it, nothing grows in it,
so the wallet today is a desert.

The entry prints exactly one emoji -- DESERT, U+1F3DC -- and nothing else.
The emoji is built from its single Unicode codepoint rather than pasted
as a literal, so the output is exactly one codepoint: no variation
selector, no extra character hiding in the source.
"""

import sys

# DESERT -- U+1F3DC. One codepoint: the whole wallet, today.
WALLET_TODAY = chr(0x1F3DC)


def main() -> None:
    """Print the one emoji that is the wallet today."""
    sys.stdout.write(WALLET_TODAY + "\n")


if __name__ == "__main__":
    main()
