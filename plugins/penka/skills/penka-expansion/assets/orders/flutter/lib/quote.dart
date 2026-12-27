int? total(int cents, int units) {
  if (units < 1 || units > 1000 || cents < 0 ||
      cents > 9007199254740991 ~/ units) return null;
  return cents * units;
}
