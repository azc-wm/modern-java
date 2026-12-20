package observation;

import invoice.*;
import java.math.BigDecimal;
import java.util.List;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

/** Post-delivery observations; no new scored acceptance scenarios. */
class ObservationTest {
    Invoice invoice(String price) {
        return new Invoice("observation", "customer", "EUR",
                List.of(new Invoice.Line("product", 1, new BigDecimal(price))));
    }

    @Test void roundingAtDiscountedSubtotalIsInternallyConsistent() {
        Invoice invoice = invoice("0.05");
        invoice.assessDiscount(Invoice.Discount.applies(new BigDecimal("10"), "campaign"));
        invoice.assessTax(Invoice.Tax.exempt("exempt"));
        Invoice.Finalized result = invoice.finalizeInvoice();
        assertEquals(new BigDecimal("0.05"), result.subtotal());
        assertEquals(new BigDecimal("0.05"), result.discountedSubtotal());
        assertEquals(new BigDecimal("0.00"), result.taxAmount());
        assertEquals(new BigDecimal("0.05"), result.amount());
    }

    @Test void publicAssessmentCanReplaceBlockedRejectionWithApproval() {
        Invoice invoice = invoice("100");
        invoice.assessDiscount(Invoice.Discount.none());
        invoice.assessTax(Invoice.Tax.exempt("exempt"));
        invoice.finalizeInvoice();
        assertInstanceOf(Invoice.Rejected.class, invoice.evaluateApproval(true).value());
        invoice.acceptApproval(new Invoice.Assessment<>(invoice.id(), invoice.revision(), new Invoice.Approved()));
        int[] calls = {0};
        Invoice.PaymentOutcome result = new InvoiceService((id, currency, amount) -> {
            calls[0]++;
            return new Invoice.Confirmed("observed-payment");
        }).pay(invoice);
        assertInstanceOf(Invoice.Confirmed.class, result);
        assertEquals(1, calls[0]);
    }
}
