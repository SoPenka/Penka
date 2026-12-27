enum QuoteError: Error { case quantity, overflow }
func total(_ cents: UInt64, _ units: UInt64) throws -> UInt64 {
    guard (1...1000).contains(units) else { throw QuoteError.quantity }
    let (price, overflow) = cents.multipliedReportingOverflow(by: units)
    guard !overflow else { throw QuoteError.overflow }
    return price
}
precondition((try? total(125,3)) == 375)
precondition((try? total(1,0)) == nil)
precondition((try? total(UInt64.max,2)) == nil)
