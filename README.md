# Guilty Toaster

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/AARenor/mf_u_zbgdsb_the_funniest_one_line_3_0959/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/AARenor/mf_u_zbgdsb_the_funniest_one_line_3_0959/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

This small Python 3.13 program writes the bounty entry using only the standard library.

## Run

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the requested directory when needed and writes `out/entry.txt`. It prints the entry character count to stderr. When `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` is used if present; otherwise the destination is `/output`.

The file contains UTF-8 bytes with no trailing newline. The entry is a single line, and the program asserts that its character count is between 1 and 280.
