package validation

import (
	"errors"
	"strings"
)

// ValidateName checks the trimmed name before storage.
func ValidateName(name string) (string, error) {
	name = strings.TrimSpace(name)
	if name == "" {
		return "", errors.New("name is required")
	}
	if len([]rune(name)) > 120 {
		return "", errors.New("name exceeds 120 characters")
	}
	return name, nil
}
