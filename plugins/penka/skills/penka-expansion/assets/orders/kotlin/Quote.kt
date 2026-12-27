data class Line(val cents: Long, val units: Int) {
    fun total(): Result<Long> = runCatching {
        require(cents >= 0 && units in 1..1000)
        Math.multiplyExact(cents, units.toLong())
    }
}
fun main() {
    check(Line(125,3).total().getOrThrow() == 375L)
    check(Line(1,0).total().isFailure)
    check(Line(Long.MAX_VALUE,2).total().exceptionOrNull() is ArithmeticException)
}
