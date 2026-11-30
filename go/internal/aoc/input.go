package aoc

import (
	"bufio"
	"errors"
	"fmt"
	"io"
	"io/fs"
	"net/http"
	"os"
	"path/filepath"
	"strings"
	"time"
)

const (
	cookieEnv = "AOC_COOKIE"
	inputURL  = "https://adventofcode.com/%d/day/%d/input"
	// The AoC maintainer asks automated tools to identify themselves.
	userAgent   = "github.com/tellewsen/adventofcode/go"
	httpTimeout = 15 * time.Second
)

// GetInput returns the puzzle input for a year and day, reading it from
// <repoRoot>/inputs/<year>/<day>.txt (the cache shared with the Python
// solutions) and downloading it on a cache miss.
func GetInput(repoRoot string, year, day int) (string, error) {
	path := filepath.Join(repoRoot, "inputs", fmt.Sprint(year), fmt.Sprintf("%d.txt", day))

	data, err := os.ReadFile(path)
	if err == nil {
		return trimInput(string(data)), nil
	}
	if !errors.Is(err, fs.ErrNotExist) {
		return "", fmt.Errorf("read cached input: %w", err)
	}

	body, err := download(repoRoot, year, day)
	if err != nil {
		return "", err
	}
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		return "", fmt.Errorf("create inputs dir: %w", err)
	}
	if err := os.WriteFile(path, body, 0o644); err != nil {
		return "", fmt.Errorf("cache input: %w", err)
	}
	return trimInput(string(body)), nil
}

func trimInput(s string) string { return strings.TrimRight(s, "\n") }

func download(repoRoot string, year, day int) ([]byte, error) {
	cookie, err := sessionCookie(repoRoot)
	if err != nil {
		return nil, err
	}

	req, err := http.NewRequest(http.MethodGet, fmt.Sprintf(inputURL, year, day), nil)
	if err != nil {
		return nil, fmt.Errorf("build request: %w", err)
	}
	req.Header.Set("User-Agent", userAgent)
	req.AddCookie(&http.Cookie{Name: "session", Value: cookie})

	client := &http.Client{Timeout: httpTimeout}
	resp, err := client.Do(req)
	if err != nil {
		return nil, fmt.Errorf("download input: %w", err)
	}
	defer resp.Body.Close()

	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, fmt.Errorf("read response: %w", err)
	}
	// Don't cache error pages (puzzle not unlocked yet, expired cookie, ...).
	if resp.StatusCode != http.StatusOK {
		return nil, fmt.Errorf("download input: %s: %s", resp.Status, strings.TrimSpace(string(body)))
	}
	return body, nil
}

// sessionCookie reads AOC_COOKIE from the environment, falling back to a
// .env file at the repo root.
func sessionCookie(repoRoot string) (string, error) {
	if v := os.Getenv(cookieEnv); v != "" {
		return v, nil
	}
	v, err := readDotEnv(filepath.Join(repoRoot, ".env"), cookieEnv)
	if err != nil {
		return "", err
	}
	if v == "" {
		return "", fmt.Errorf("%s is not set (export it or put it in %s)", cookieEnv, filepath.Join(repoRoot, ".env"))
	}
	return v, nil
}

func readDotEnv(path, name string) (string, error) {
	f, err := os.Open(path)
	if errors.Is(err, fs.ErrNotExist) {
		return "", nil
	}
	if err != nil {
		return "", fmt.Errorf("open .env: %w", err)
	}
	defer f.Close()

	sc := bufio.NewScanner(f)
	for sc.Scan() {
		line := strings.TrimSpace(sc.Text())
		k, v, ok := strings.Cut(line, "=")
		if !ok || strings.TrimSpace(strings.TrimPrefix(k, "export ")) != name {
			continue
		}
		return strings.Trim(strings.TrimSpace(v), `"'`), nil
	}
	if err := sc.Err(); err != nil {
		return "", fmt.Errorf("read .env: %w", err)
	}
	return "", nil
}
