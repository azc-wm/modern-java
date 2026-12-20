package invoice;

import java.util.ArrayDeque;
import java.util.Queue;

public interface PaymentProvider {
    Invoice.PaymentOutcome submit(String invoiceId, String currency, java.math.BigDecimal amount);

    final class InMemory implements PaymentProvider {
        private final Queue<Invoice.PaymentOutcome> outcomes = new ArrayDeque<>();
        public InMemory enqueue(Invoice.PaymentOutcome outcome) { outcomes.add(outcome); return this; }
        @Override public Invoice.PaymentOutcome submit(String invoiceId, String currency, java.math.BigDecimal amount) {
            if (outcomes.isEmpty()) throw new IllegalStateException("no simulated payment outcome configured");
            return outcomes.remove();
        }
    }
}
