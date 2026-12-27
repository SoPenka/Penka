package validation

import (
	"strings"
	"testing"
)

func TestValidateName(t *testing.T) {
	for _, tc := range []struct {
		input string
		want  string
		fail  bool
	}{
		{"  پارسا  ", "پارسا", false},
		{"  ", "", true},
		{strings.Repeat("x", 121), "", true},
	} {
		got, err := ValidateName(tc.input)
		if (err != nil) != tc.fail || got != tc.want {
			t.Errorf("ValidateName(%q) = %q, %v", tc.input, got, err)
		}
	}
}
