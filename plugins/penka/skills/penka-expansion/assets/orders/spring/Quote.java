import org.springframework.web.bind.annotation.*;
import org.springframework.http.*;
@RestController
public class Quote {
    @GetMapping("/quote")
    public ResponseEntity<Long> quote(@RequestParam("cents") long cents, @RequestParam("units") int units) {
        if (cents < 0 || units < 1 || units > 1000) return ResponseEntity.badRequest().build();
        try { return ResponseEntity.ok(Math.multiplyExact(cents, (long)units)); }
        catch (ArithmeticException overflow) { return ResponseEntity.badRequest().build(); }
    }
    public static void main(String[] args) {
        Quote api = new Quote();
        if (api.quote(125,3).getBody() != 375L || api.quote(-1,1).getStatusCode().value()!=400 ||
            api.quote(Long.MAX_VALUE,2).getStatusCode().value()!=400) throw new AssertionError();
    }
}
