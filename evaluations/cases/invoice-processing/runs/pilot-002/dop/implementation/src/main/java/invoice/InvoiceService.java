package invoice;

import java.util.Objects;

public final class InvoiceService {
    private final PaymentProvider provider;
    public InvoiceService(PaymentProvider provider) { this.provider = Objects.requireNonNull(provider); }
    public Invoice.PaymentOutcome pay(Invoice invoice) {
        if (invoice.finalized() == null) throw new IllegalStateException("invoice must be finalized before payment");
        if (!(invoice.payment() instanceof Invoice.Confirmed) && invoice.payment() instanceof Invoice.Unknown) throw new IllegalStateException("unknown payment must be resolved first");
        Invoice.PaymentOutcome outcome = provider.submit(invoice.id(), invoice.currency(), invoice.finalized().amount());
        invoice.recordPayment(outcome);
        return outcome;
    }
}
