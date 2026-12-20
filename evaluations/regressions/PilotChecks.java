import invoice.Invoice;
import invoice.InvoiceService;
import invoice.PaymentProvider;
import java.math.BigDecimal;
import java.util.List;

import static invoice.Invoice.*;

// Characterization of the archived pilot. A reproduced defect is not a passing product.
class PilotChecks {
    static Invoice priced(String id, int amount) {
        var invoice = new Invoice(id, "C", "EUR",
                List.of(new Line("P", 1, BigDecimal.valueOf(amount))));
        invoice.assessDiscount(Discount.none());
        invoice.assessTax(Tax.exempt("exempt"));
        invoice.finalizeInvoice();
        return invoice;
    }

    static void check(boolean condition, String detail) {
        if (!condition) throw new AssertionError(detail);
    }

    static class Counter implements PaymentProvider {
        int calls;
        public PaymentOutcome submit(String id, String currency, BigDecimal amount) {
            calls++;
            return new Confirmed("payment");
        }
    }

    static void observeDenial(Invoice invoice) {
        var counter = new Counter();
        try {
            new InvoiceService(counter).pay(invoice);
            throw new AssertionError("Expected a rejection");
        } catch (IllegalStateException expected) {
            check(counter.calls == 1, "Archived late guard changed");
            System.out.println(invoice.id() + " calls before rejection = " + counter.calls);
        }
    }

    public static void main(String[] args) {
        var counter = new Counter();
        var service = new InvoiceService(counter);
        for (int amount : new int[]{100, 10001}) {
            var blocked = priced("blocked-" + amount, amount);
            check(blocked.evaluateApproval(true).value() instanceof Rejected r
                    && r.reason().contains("blocked"), "Wrong precedence or rejection reason");
            observeDenial(blocked);
        }
        var forged = priced("forged", 100);
        forged.evaluateApproval(true);
        forged.acceptApproval(new Assessment<>(forged.id(), forged.revision(), new Approved()));
        check(service.pay(forged) instanceof Confirmed, "Fabricated approval behavior changed");
        observeDenial(forged);

        var stale = priced("stale", 100);
        var prior = stale.evaluateApproval(false);
        stale.evaluateApproval(true);
        stale.acceptApproval(prior);
        check(service.pay(stale) instanceof Confirmed && counter.calls == 2, "Replay behavior changed");
        System.out.println("Fabricated and superseded approvals both authorized payment");

        var review = priced("pending", 10001);
        review.evaluateApproval(false);
        try {
            new InvoiceService(new PaymentProvider.InMemory()).pay(review);
            throw new AssertionError("Expected empty provider failure");
        } catch (IllegalStateException expected) {
            check(expected.getMessage().contains("no simulated payment"), "Unexpected rejection");
        }
        observeDenial(review);
    }
}
