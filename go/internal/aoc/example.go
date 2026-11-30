package aoc

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// Example returns a puzzle example for tests, read from
// <repoRoot>/inputs/<year>/<day>.<name>.txt. Examples are copied from the
// puzzle text, which the Advent of Code maintainer asks not to republish, so
// they live next to the gitignored inputs instead of in the test source.
// The test is skipped when the file has not been created yet.
func Example(t testing.TB, year, day int, name string) string {
	t.Helper()
	root, err := ModuleRoot()
	if err != nil {
		t.Fatal(err)
	}
	path := ExamplePath(filepath.Dir(root), year, day, name)
	data, err := os.ReadFile(path)
	if errors.Is(err, fs.ErrNotExist) {
		t.Skipf("example not found; paste it into %s", path)
	}
	if err != nil {
		t.Fatalf("read example: %v", err)
	}
	// Pasted examples often pick up stray blank lines at either end.
	return strings.Trim(string(data), "\n")
}

// ExamplePath is where Example looks for a puzzle example.
func ExamplePath(repoRoot string, year, day int, name string) string {
	return filepath.Join(repoRoot, "inputs", fmt.Sprint(year), fmt.Sprintf("%d.%s.txt", day, name))
}

// ModuleRoot walks up from the working directory to the directory holding
// go.mod, so commands and tests work from any subdirectory of the module.
func ModuleRoot() (string, error) {
	dir, err := os.Getwd()
	if err != nil {
		return "", err
	}
	for {
		_, err := os.Stat(filepath.Join(dir, "go.mod"))
		if err == nil {
			return dir, nil
		}
		if !errors.Is(err, fs.ErrNotExist) {
			return "", err
		}
		parent := filepath.Dir(dir)
		if parent == dir {
			return "", errors.New("go.mod not found; run from inside the go/ directory")
		}
		dir = parent
	}
}
