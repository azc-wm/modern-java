package invoice;

import java.util.ArrayDeque;
import java.util.Queue;

/** Deterministic provider useful for local runs and tests. */
public final class InMemoryPaymentProvider implements PaymentProvider {
    private final Queue<PaymentStatus> outcomes = new ArrayDeque<>();
    public InMemoryPaymentProvider(PaymentStatus... outcomes) { for (PaymentStatus outcome : outcomes) this.outcomes.add(outcome); }
    @Override public PaymentStatus pay(PaymentRequest request) {
        if (outcomes.isEmpty()) throw new IllegalStateException("No simulated payment outcome configured");
        return outcomes.remove();
    }
}
