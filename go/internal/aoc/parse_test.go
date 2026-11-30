package aoc

import (
	"os"
	"slices"
	"testing"
)

func TestInts(t *testing.T) {
	got := Ints("Sensor at x=2, y=-18: beacon at 10,0")
	want := []int{2, -18, 10, 0}
	if !slices.Equal(got, want) {
		t.Fatalf("Ints() = %v, want %v", got, want)
	}
}

func TestReadDotEnv(t *testing.T) {
	path := t.TempDir() + "/.env"
	if err := os.WriteFile(path, []byte("OTHER=1\nexport AOC_COOKIE=\"abc\"\n"), 0o600); err != nil {
		t.Fatal(err)
	}
	got, err := readDotEnv(path, "AOC_COOKIE")
	if err != nil || got != "abc" {
		t.Fatalf("readDotEnv() = %q, %v; want \"abc\", nil", got, err)
	}
}
