package aoc

import (
	"regexp"
	"strconv"
	"strings"
)

// Lines splits input into lines.
func Lines(input string) []string {
	return strings.Split(input, "\n")
}

// Blocks splits input on blank lines.
func Blocks(input string) []string {
	return strings.Split(input, "\n\n")
}

// Grid splits input into a slice of byte rows, indexed grid[row][col].
func Grid(input string) [][]byte {
	lines := Lines(input)
	grid := make([][]byte, len(lines))
	for i, l := range lines {
		grid[i] = []byte(l)
	}
	return grid
}

var intRe = regexp.MustCompile(`-?\d+`)

// Ints extracts every (optionally negative) integer in s, ignoring any
// other characters. Handy for lines like "Sensor at x=2, y=-18".
func Ints(s string) []int {
	matches := intRe.FindAllString(s, -1)
	out := make([]int, len(matches))
	for i, m := range matches {
		out[i] = Atoi(m)
	}
	return out
}

// Atoi parses an int and panics on failure. Puzzle input is trusted, so a
// parse error means the parsing logic is wrong and should fail loudly.
func Atoi(s string) int {
	n, err := strconv.Atoi(strings.TrimSpace(s))
	if err != nil {
		panic(err)
	}
	return n
}
