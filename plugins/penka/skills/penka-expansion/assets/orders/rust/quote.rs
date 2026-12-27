#[derive(PartialEq,Debug)]
enum Error { Quantity, Overflow }
fn total(cents: u64, units: u16) -> Result<u64, Error> {
    if !(1..=1000).contains(&units) { return Err(Error::Quantity); }
    cents.checked_mul(units.into()).ok_or(Error::Overflow)
}
#[test]
fn quote_boundaries() {
    assert_eq!(total(125,3),Ok(375));
    assert_eq!(total(1,0),Err(Error::Quantity));
    assert_eq!(total(u64::MAX,2),Err(Error::Overflow));
}
