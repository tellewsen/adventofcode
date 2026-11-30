// Command aoc runs and scaffolds Advent of Code solutions.
//
//	go run . <year> <day> [-p]   run a solution (-p also prints the input)
//	go run . new <year> <day>    create y<year>/dayNN.go and its test
package main

import (
	"errors"
	"flag"
	"fmt"
	"os"
	"path/filepath"
	"strconv"
	"time"

	"github.com/tellewsen/adventofcode/go/internal/aoc"
)

func main() {
	if err := run(os.Args[1:]); err != nil {
		fmt.Fprintln(os.Stderr, "error:", err)
		os.Exit(1)
	}
}

func run(args []string) error {
	if len(args) > 0 && args[0] == "new" {
		year, day, err := parseYearDay(args[1:])
		if err != nil {
			return err
		}
		root, err := aoc.ModuleRoot()
		if err != nil {
			return err
		}
		return scaffold(root, year, day)
	}

	fset := flag.NewFlagSet("aoc", flag.ContinueOnError)
	printInput := fset.Bool("p", false, "print the puzzle input")
	fset.Usage = func() {
		fmt.Fprintln(fset.Output(), "usage: go run . <year> <day> [-p]\n       go run . new <year> <day>")
	}
	// Accept the flag before or after the positional arguments.
	if err := fset.Parse(args); err != nil {
		return err
	}
	pos := fset.Args()
	if len(pos) > 2 {
		if err := fset.Parse(pos[2:]); err != nil {
			return err
		}
		pos = pos[:2]
	}
	year, day, err := parseYearDay(pos)
	if err != nil {
		fset.Usage()
		return err
	}

	solve, ok := aoc.Lookup(year, day)
	if !ok {
		return fmt.Errorf("no solution for %d day %d (create one with: go run . new %d %d)", year, day, year, day)
	}
	root, err := aoc.ModuleRoot()
	if err != nil {
		return err
	}
	input, err := aoc.GetInput(filepath.Dir(root), year, day)
	if err != nil {
		return err
	}
	if *printInput {
		fmt.Printf("Input:\n%s\n", input)
	}

	start := time.Now()
	p1, p2 := solve(input)
	elapsed := time.Since(start)
	fmt.Printf("Part1: %v\nPart2: %v\n(%s)\n", p1, p2, elapsed.Round(time.Microsecond))
	return nil
}

func parseYearDay(args []string) (year, day int, err error) {
	if len(args) != 2 {
		return 0, 0, errors.New("expected <year> <day>")
	}
	year, err = strconv.Atoi(args[0])
	if err != nil {
		return 0, 0, fmt.Errorf("invalid year %q", args[0])
	}
	day, err = strconv.Atoi(args[1])
	if err != nil || day < 1 || day > 25 {
		return 0, 0, fmt.Errorf("invalid day %q", args[1])
	}
	return year, day, nil
}
