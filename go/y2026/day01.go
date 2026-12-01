package y2026

import (
	"sort"

	"github.com/tellewsen/adventofcode/go/internal/aoc"
)

func init() { aoc.Register(2026, 1, day01) }

func day01(input string) (any, any) {
	return day01Part1(input), day01Part2(input)
}

func helper(input string) []struct {
	line  int
	count int
} {
	lines := aoc.Lines(input)
	frequencies := make(map[int]int)
	for _, line := range lines {
		frequencies[aoc.Atoi(line)]++
	}
	// descending order of frequencies
	orderedFrequencies := make([]struct {
		line  int
		count int
	}, 0, len(frequencies))
	for line, count := range frequencies {
		orderedFrequencies = append(orderedFrequencies, struct {
			line  int
			count int
		}{line, count})
	}
	sort.Slice(orderedFrequencies, func(i, j int) bool {
		return orderedFrequencies[i].count > orderedFrequencies[j].count
	})
	return orderedFrequencies
}
func day01Part1(input string) any {
	//three largest numbers multiplied together
	orderedFrequencies := helper(input)
	return orderedFrequencies[0].line * orderedFrequencies[1].line * orderedFrequencies[2].line
}

func day01Part2(input string) any {
	orderedFrequencies := helper(input)
	return orderedFrequencies[len(orderedFrequencies)-1].line * orderedFrequencies[len(orderedFrequencies)-2].line * orderedFrequencies[len(orderedFrequencies)-3].line
}
