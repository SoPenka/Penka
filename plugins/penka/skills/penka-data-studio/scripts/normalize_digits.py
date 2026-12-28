"""Preserve leading zeroes, punctuation, and internal whitespace in string identifiers."""
def clean(text):
    return text.strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩','01234567890123456789'))
