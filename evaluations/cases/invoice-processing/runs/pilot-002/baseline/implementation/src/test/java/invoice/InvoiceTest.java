package invoice;

import static org.junit.jupiter.api.Assertions.*;
import java.math.BigDecimal;
import java.util.Currency;
import java.util.List;
import org.junit.jupiter.api.Test;

class InvoiceTest {
    private static BigDecimal d(String s) { return new BigDecimal(s); }
    private static Invoice invoice(String id, String price, int qty) {
        return new Invoice(id, "customer", Currency.getInstance("USD"), List.of(new InvoiceLine("product", qty, d(price))));
    }
    private static void assess(Invoice i, String discount, String tax) {
        i.assessDiscount(d(discount), "campaign");
        i.assessTax(true, d(tax), null);
    }

    @Test void completesDiscountTaxApprovalFinalizationAndPayment() {
        Invoice i = invoice("i1", "100.00", 2);
        assess(i, "10", "8.25");
        assertEquals(d("20.00"), i.discountAssessment().amount());
        assertEquals(d("14.85"), i.taxAssessment().amount());
        assertEquals(ApprovalDecision.Outcome.APPROVED, i.evaluateApproval(false).outcome());
        assertEquals(d("194.85"), i.finalizeInvoice().amount());
        assertInstanceOf(PaymentStatus.Confirmed.class, i.submitPayment(new InMemoryPaymentProvider(new PaymentStatus.Confirmed("p-1"))));
        assertThrows(IllegalStateException.class, () -> i.submitPayment(new InMemoryPaymentProvider(new PaymentStatus.Confirmed("p-2"))));
    }

    @Test void rejectsInvalidInvoiceInput() {
        assertThrows(IllegalArgumentException.class, () -> new Invoice("i", "c", Currency.getInstance("USD"), List.of()));
        assertThrows(IllegalArgumentException.class, () -> new InvoiceLine("p", 0, d("1")));
        assertThrows(IllegalArgumentException.class, () -> new InvoiceLine("p", 1, d("-1")));
    }

    @Test void roundsHalfUpAndSupportsExemptionAndFullDiscount() {
        Invoice i = invoice("i", "0.05", 1);
        i.assessDiscount(d("0"), "No campaign");
        i.assessTax(true, d("10"), null);
        assertEquals(d("0.01"), i.taxAssessment().amount());
        Invoice exempt = invoice("e", "100", 1);
        exempt.assessDiscount(d("100"), "Full credit");
        exempt.assessTax(false, d("100"), "Exempt by law");
        assertEquals(d("0.00"), exempt.taxAssessment().amount());
        assertEquals("Exempt by law", exempt.taxAssessment().reason());
        assertEquals(d("0.00"), exempt.finalizeInvoice().amount());
    }

    @Test void enforcesAssessmentOrderAndInvalidatesOnLineEdit() {
        Invoice i = invoice("i", "10", 1);
        assertThrows(IllegalStateException.class, () -> i.assessTax(true, d("5"), null));
        assess(i, "0", "0"); i.evaluateApproval(false);
        i.modifyLines(List.of(new InvoiceLine("p", 2, d("10"))));
        assertNull(i.discountAssessment()); assertNull(i.taxAssessment()); assertNull(i.approvalDecision());
        assertThrows(IllegalStateException.class, i::finalizeInvoice);
    }

    @Test void rejectsCrossInvoiceOrStaleAssessmentsAndFinalizedEdits() {
        Invoice a = invoice("a", "10", 1), b = invoice("b", "10", 1);
        DiscountAssessment foreign = a.assessDiscount(d("0"), "none");
        assertEquals("a", foreign.invoiceId());
        assertThrows(IllegalStateException.class, () -> b.assessTax(true, d("0"), null));
        assess(a, "0", "0"); a.finalizeInvoice();
        assertThrows(IllegalStateException.class, () -> a.modifyLines(List.of(new InvoiceLine("p", 2, d("10")))));
    }

    @Test void approvalPrecedenceReviewAndReviewerApproval() {
        Invoice i = invoice("i", "10001", 1); assess(i, "0", "0");
        assertEquals(ApprovalDecision.Outcome.REQUIRES_REVIEW, i.evaluateApproval(false).outcome());
        assertThrows(IllegalStateException.class, () -> i.submitPayment(new InMemoryPaymentProvider(new PaymentStatus.Confirmed("x"))));
        i.approveAfterReview("reviewer"); i.finalizeInvoice();
        assertEquals(ApprovalDecision.Outcome.APPROVED, i.approvalDecision().outcome());
        Invoice blocked = invoice("b", "20000", 1); assess(blocked, "0", "0");
        assertEquals(ApprovalDecision.Outcome.REJECTED, blocked.evaluateApproval(true).outcome());
        assertThrows(IllegalStateException.class, () -> blocked.approveAfterReview("r"));
    }

    @Test void unknownPaymentRequiresResolutionAndDeclinesCanBeRetried() {
        Invoice i = invoice("i", "10", 1); assess(i, "0", "0"); i.evaluateApproval(false); i.finalizeInvoice();
        assertInstanceOf(PaymentStatus.Unknown.class, i.submitPayment(new InMemoryPaymentProvider(new PaymentStatus.Unknown("ref"))));
        assertThrows(IllegalStateException.class, () -> i.submitPayment(new InMemoryPaymentProvider(new PaymentStatus.Confirmed("p"))));
        i.resolveUnknownAsDeclined("not captured");
        assertInstanceOf(PaymentStatus.Confirmed.class, i.submitPayment(new InMemoryPaymentProvider(new PaymentStatus.Confirmed("p"))));
    }

    @Test void validatesPercentagesAndReviewThreshold() {
        Invoice i = invoice("i", "10000", 1);
        assertThrows(IllegalArgumentException.class, () -> i.assessDiscount(d("101"), "bad"));
        assess(i, "0", "0");
        assertEquals(ApprovalDecision.Outcome.APPROVED, i.evaluateApproval(false).outcome());
        Invoice over = invoice("o", "10000.01", 1); assess(over, "0", "0");
        assertEquals(ApprovalDecision.Outcome.REQUIRES_REVIEW, over.evaluateApproval(false).outcome());
    }
}
