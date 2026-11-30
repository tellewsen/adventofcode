// Package aoc holds the shared plumbing for Advent of Code solutions:
// the solver registry, input fetching and small parsing helpers.
package aoc

import "fmt"

// Solver takes the puzzle input (trailing newline trimmed) and returns the
// answers to part 1 and part 2. Return nil for a part that is not solved yet.
type Solver func(input string) (part1, part2 any)

type key struct{ year, day int }

var solvers = map[key]Solver{}

// Register makes a solver available to the runner. Call it from an init
// function in the day's file.
func Register(year, day int, s Solver) {
	k := key{year, day}
	if _, dup := solvers[k]; dup {
		panic(fmt.Sprintf("solver for %d day %d registered twice", year, day))
	}
	solvers[k] = s
}

// Lookup returns the registered solver for a year and day.
func Lookup(year, day int) (Solver, bool) {
	s, ok := solvers[key{year, day}]
	return s, ok
}
