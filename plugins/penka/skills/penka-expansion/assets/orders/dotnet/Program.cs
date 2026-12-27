using System;
using System.Threading;
static long Quote(long cents, int units, CancellationToken token = default) {
    token.ThrowIfCancellationRequested();
    if (units is < 1 or > 1000 || cents < 0) throw new ArgumentOutOfRangeException();
    return checked(cents * units);
}
if (Quote(125, 3) != 375) throw new Exception();
try { Quote(1, 0); throw new Exception(); } catch (ArgumentOutOfRangeException) {}
try { Quote(long.MaxValue, 2); throw new Exception(); } catch (OverflowException) {}
try { Quote(1, 1, new CancellationToken(true)); throw new Exception(); } catch (OperationCanceledException) {}
