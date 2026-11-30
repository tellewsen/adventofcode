# Advent of Code in Go

Go is pinned in `mise.toml`; run `mise install` once in this directory.

## Daily loop

```sh
go run . new 2026 1        # creates y2026/day01.go + day01_test.go
# paste the example into ../inputs/2026/1.example.txt,
# then set the expected answers in day01_test.go
go test ./y2026 -run Day01 # check against the example
go run . 2026 1            # solve the real input (add -p to print it)
```

`new` also regenerates `years.go`, which blank-imports each `y<year>`
package so that its solvers register with the runner.

## Input

Inputs are cached in `../inputs/<year>/<day>.txt`, shared with the Python
solutions, and are gitignored. On a cache miss the input is downloaded using
the session cookie from `AOC_COOKIE` (environment, or `../.env`). Error
responses, for example a puzzle that is not unlocked yet, are not cached.

Examples live next to the inputs as `../inputs/<year>/<day>.<name>.txt`
(normally `example`), also gitignored, because the AoC maintainer asks that
puzzle text not be republished. Tests read them with `aoc.Example` and skip
when the file is missing.

Solvers get the input with its trailing newline removed. Helpers in
`internal/aoc`: `Lines`, `Blocks`, `Grid`, `Ints`, `Atoi`.
