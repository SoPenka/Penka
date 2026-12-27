import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:penka_quote/main.dart';
void main() {
  testWidgets('price and invalid input', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: QuotePage()));
    await tester.enterText(find.byType(TextField), '3');
    await tester.pump();
    expect(find.text('375 cents'), findsOneWidget);
    await tester.enterText(find.byType(TextField), '0');
    await tester.pump();
    expect(find.text('Enter 1–1000'), findsOneWidget);
  });
}
