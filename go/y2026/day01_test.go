package y2026

import (
	"fmt"
	"testing"

	"github.com/tellewsen/adventofcode/go/internal/aoc"
)

// Paste the puzzle's example into inputs/2026/1.example.txt at the repo root (gitignored:
// the puzzle text must not be republished) and fill in the expected answers.
// A part with a different example can name its own file, e.g. "example2".
func TestDay01(t *testing.T) {
	tests := []struct {
		name    string
		solve   func(string) any
		example string
		want    any
	}{
		{"part1", day01Part1, "example", nil},
		{"part2", day01Part2, "example", nil},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if tt.want == nil {
				t.Skip("expected answer not filled in")
			}
			got := tt.solve(aoc.Example(t, 2026, 1, tt.example))
			// Compare formatted values so an int answer matches an int64 one.
			if fmt.Sprint(got) != fmt.Sprint(tt.want) {
				t.Errorf("got %v, want %v", got, tt.want)
			}
		})
	}
}
