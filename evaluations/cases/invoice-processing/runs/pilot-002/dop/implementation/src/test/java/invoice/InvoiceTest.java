package invoice;

import org.junit.jupiter.api.Test;
import java.math.BigDecimal;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class InvoiceTest {
    private Invoice invoice(String id, int quantity, String price) {
        return new Invoice(id, "C1", "USD", List.of(new Invoice.Line("P1", quantity, new BigDecimal(price))));
    }
    private void assessments(Invoice i, String discount, String tax) {
        i.assessDiscount(Invoice.Discount.applies(new BigDecimal(discount), "campaign"));
        i.assessTax(Invoice.Tax.taxable(new BigDecimal(tax)));
    }
    private void approve(Invoice i) { i.finalizeInvoice(); i.evaluateApproval(false); }

    @Test void processesInvoiceAndRoundsHalfUp() {
        Invoice i = invoice("I1", 3, "0.335");
        assessments(i, "10", "8.25");
        Invoice.Finalized f = i.finalizeInvoice();
        assertEquals(new BigDecimal("1.01"), f.subtotal());
        assertEquals(new BigDecimal("0.91"), f.discountedSubtotal());
        assertEquals(new BigDecimal("0.08"), f.taxAmount());
        assertEquals(new BigDecimal("0.99"), f.amount());
        assertInstanceOf(Invoice.Approved.class, i.evaluateApproval(false).value());
    }
    @Test void rejectsInvalidInput() {
        assertThrows(IllegalArgumentException.class, () -> new Invoice.Line("P", 0, BigDecimal.ONE));
        assertThrows(IllegalArgumentException.class, () -> new Invoice.Line("P", 1, new BigDecimal("-1")));
        assertThrows(IllegalArgumentException.class, () -> new Invoice("I", "C", "USD", List.of()));
        assertThrows(IllegalArgumentException.class, () -> Invoice.Discount.applies(new BigDecimal("101"), "x"));
        assertThrows(IllegalArgumentException.class, () -> Invoice.Tax.taxable(new BigDecimal("-1")));
    }
    @Test void discountAndExemptionCombine() {
        Invoice i = invoice("I", 1, "100");
        i.assessDiscount(Invoice.Discount.applies(new BigDecimal("25"), "loyalty"));
        i.assessTax(Invoice.Tax.exempt("resale"));
        Invoice.Finalized f = i.finalizeInvoice();
        assertEquals(new BigDecimal("75.00"), f.discountedSubtotal());
        assertEquals(new BigDecimal("0.00"), f.taxAmount());
        assertEquals("resale", f.tax().exemptionReason());
    }
    @Test void approvalPrecedenceAndReview() {
        Invoice blocked = invoice("B", 200, "100"); assessments(blocked, "0", "0"); blocked.finalizeInvoice();
        assertInstanceOf(Invoice.Rejected.class, blocked.evaluateApproval(true).value());
        Invoice review = invoice("R", 101, "100"); assessments(review, "0", "0"); review.finalizeInvoice();
        assertInstanceOf(Invoice.ReviewRequired.class, review.evaluateApproval(false).value());
        assertThrows(IllegalStateException.class, () -> new InvoiceService(new PaymentProvider.InMemory()).pay(review));
        review.approveAfterReview("checked");
        PaymentProvider.InMemory provider = new PaymentProvider.InMemory().enqueue(new Invoice.Confirmed("reviewed-payment"));
        assertInstanceOf(Invoice.Confirmed.class, new InvoiceService(provider).pay(review));
    }
    @Test void modificationInvalidatesAssessmentsAndFinalizedIsImmutable() {
        Invoice i = invoice("I", 1, "10");
        Invoice.Assessment<Invoice.Discount> old = i.assessDiscount(Invoice.Discount.none());
        i.assessTax(Invoice.Tax.taxable(BigDecimal.ZERO));
        i.replaceLines(List.of(new Invoice.Line("P", 2, BigDecimal.TEN)));
        assertThrows(IllegalArgumentException.class, () -> i.acceptDiscount(old));
        assertThrows(IllegalStateException.class, i::finalizeInvoice);
        assessments(i, "0", "0"); i.finalizeInvoice();
        assertThrows(IllegalStateException.class, () -> i.replaceLines(List.of(new Invoice.Line("P", 1, BigDecimal.ONE))));
    }
    @Test void rejectsCrossInvoiceAssessments() {
        Invoice a = invoice("A", 1, "1"), b = invoice("B", 1, "1");
        assertThrows(IllegalArgumentException.class, () -> b.acceptDiscount(a.assessDiscount(Invoice.Discount.none())));
    }
    @Test void paymentOutcomesAndUnknownResolution() {
        Invoice i = invoice("I", 1, "25"); assessments(i, "0", "0"); approve(i);
        PaymentProvider.InMemory provider = new PaymentProvider.InMemory().enqueue(new Invoice.Unknown("ref-1")).enqueue(new Invoice.Confirmed("pay-1"));
        InvoiceService service = new InvoiceService(provider);
        assertInstanceOf(Invoice.Unknown.class, service.pay(i));
        assertThrows(IllegalStateException.class, () -> service.pay(i));
        i.resolveUnknown(new Invoice.Declined("provider confirmed no charge"));
        assertInstanceOf(Invoice.Confirmed.class, service.pay(i));
        assertThrows(IllegalStateException.class, () -> service.pay(i));
    }
    @Test void declinedCanBeRetried() {
        Invoice i = invoice("I", 1, "25"); assessments(i, "0", "0"); approve(i);
        PaymentProvider.InMemory provider = new PaymentProvider.InMemory().enqueue(new Invoice.Declined("insufficient funds")).enqueue(new Invoice.Confirmed("p2"));
        InvoiceService service = new InvoiceService(provider);
        assertInstanceOf(Invoice.Declined.class, service.pay(i));
        assertInstanceOf(Invoice.Confirmed.class, service.pay(i));
    }
}
