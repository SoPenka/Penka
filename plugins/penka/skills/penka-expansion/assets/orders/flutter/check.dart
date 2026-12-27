import 'lib/quote.dart';
void main() {
  if (total(125, 3) != 375 || total(1, 0) != null ||
      total(9007199254740991, 2) != null) throw StateError('quote');
}
