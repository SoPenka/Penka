import 'package:flutter/material.dart';
import 'quote.dart';
void main() => runApp(const MaterialApp(home: QuotePage()));
class QuotePage extends StatefulWidget {
  const QuotePage({super.key});
  @override
  State<QuotePage> createState() => _QuoteState();
}
class _QuoteState extends State<QuotePage> {
  int? price;
  @override
  Widget build(BuildContext context) => Scaffold(body: SafeArea(child:
    ListView(padding: const EdgeInsets.all(24), children: [
      TextField(decoration: const InputDecoration(labelText: 'Units at 125 cents'),
        keyboardType: TextInputType.number,
        onChanged: (v) => setState(() { price = total(125, int.tryParse(v) ?? 0); })),
      Semantics(liveRegion: true, child: Text(price == null ? 'Enter 1–1000' : '$price cents'))
    ])));
}
