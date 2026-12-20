package invoice;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Currency;
import java.util.List;
import java.util.Objects;

/** Invoice lifecycle aggregate. All changes to lines advance the revision. */
public final class Invoice {
    private final String id;
    private final String customerId;
    private final Currency currency;
    private List<InvoiceLine> lines;
    private long revision;
    private DiscountAssessment discount;
    private TaxAssessment tax;
    private ApprovalDecision approval;
    private FinalizedInvoice finalized;
    private PaymentStatus payment = PaymentStatus.notSubmitted();

    public Invoice(String id, String customerId, Currency currency, List<InvoiceLine> lines) {
        this.id = required(id, "invoiceId");
        this.customerId = required(customerId, "customerId");
        this.currency = Objects.requireNonNull(currency, "currency");
        this.lines = validLines(lines);
    }

    public String id() { return id; }
    public String customerId() { return customerId; }
    public Currency currency() { return currency; }
    public List<InvoiceLine> lines() { return lines; }
    public long revision() { return revision; }
    public BigDecimal subtotal() {
        return lines.stream().map(InvoiceLine::total).reduce(BigDecimal.ZERO, BigDecimal::add).setScale(2, RoundingMode.HALF_UP);
    }
    public DiscountAssessment discountAssessment() { return discount; }
    public TaxAssessment taxAssessment() { return tax; }
    public ApprovalDecision approvalDecision() { return approval; }
    public FinalizedInvoice finalized() { return finalized; }
    public PaymentStatus paymentStatus() { return payment; }

    public void modifyLines(List<InvoiceLine> newLines) {
        ensureNotFinalized();
        lines = validLines(newLines);
        revision++;
        discount = null; tax = null; approval = null;
    }

    public DiscountAssessment assessDiscount(BigDecimal percent, String reason) {
        ensureNotFinalized();
        requirePercent(percent, "discountPercent");
        BigDecimal amount = subtotal().multiply(percent).divide(new BigDecimal("100"), 2, RoundingMode.HALF_UP);
        discount = new DiscountAssessment(id, revision, percent, amount, percent.signum() > 0 ? required(reason, "discountReason") : "No discount");
        tax = null; approval = null;
        return discount;
    }

    public TaxAssessment assessTax(boolean taxable, BigDecimal rate, String exemptionReason) {
        ensureNotFinalized();
        if (discount == null || discount.revision() != revision || !discount.invoiceId().equals(id)) throw new IllegalStateException("Current discount assessment is required");
        requirePercent(rate, "taxRate");
        BigDecimal base = subtotal().subtract(discount.amount());
        BigDecimal amount = taxable ? base.multiply(rate).divide(new BigDecimal("100"), 2, RoundingMode.HALF_UP) : BigDecimal.ZERO.setScale(2);
        tax = new TaxAssessment(id, revision, taxable, rate, amount, taxable ? "Taxable" : required(exemptionReason, "exemptionReason"));
        approval = null;
        return tax;
    }

    public ApprovalDecision evaluateApproval(boolean blockedAccount) {
        requireAssessments();
        BigDecimal total = discountedSubtotal().add(tax.amount()).setScale(2, RoundingMode.HALF_UP);
        approval = blockedAccount ? ApprovalDecision.rejected(id, revision, "Customer account is blocked")
                : total.compareTo(new BigDecimal("10000.00")) > 0 ? ApprovalDecision.review(id, revision, "Final amount exceeds 10,000")
                : ApprovalDecision.approved(id, revision);
        return approval;
    }

    public void approveAfterReview(String reviewer) {
        requireAssessments();
        if (approval == null || approval.outcome() != ApprovalDecision.Outcome.REQUIRES_REVIEW || approval.revision() != revision)
            throw new IllegalStateException("A current review decision is required");
        approval = ApprovalDecision.approvedByReviewer(id, revision, required(reviewer, "reviewer"));
    }

    public FinalizedInvoice finalizeInvoice() {
        ensureNotFinalized(); requireAssessments();
        BigDecimal discounted = discountedSubtotal();
        finalized = new FinalizedInvoice(id, revision, subtotal(), discount, tax, discounted.add(tax.amount()).setScale(2, RoundingMode.HALF_UP));
        return finalized;
    }

    public PaymentStatus submitPayment(PaymentProvider provider) {
        Objects.requireNonNull(provider, "provider");
        if (finalized == null) throw new IllegalStateException("Invoice must be finalized before payment");
        if (approval == null || approval.revision() != revision || approval.outcome() != ApprovalDecision.Outcome.APPROVED)
            throw new IllegalStateException("Current approval is required before payment");
        if (payment instanceof PaymentStatus.Unknown) throw new IllegalStateException("Unknown payment must be resolved first");
        if (payment instanceof PaymentStatus.Confirmed) throw new IllegalStateException("Invoice is already paid");
        payment = Objects.requireNonNull(provider.pay(new PaymentRequest(id, currency, finalized.amount())), "provider outcome");
        return payment;
    }

    public void resolveUnknownAsConfirmed(String paymentId) {
        if (!(payment instanceof PaymentStatus.Unknown u)) throw new IllegalStateException("No unknown payment to resolve");
        payment = new PaymentStatus.Confirmed(required(paymentId, "paymentId"));
    }
    public void resolveUnknownAsDeclined(String reason) {
        if (!(payment instanceof PaymentStatus.Unknown)) throw new IllegalStateException("No unknown payment to resolve");
        payment = new PaymentStatus.Declined(required(reason, "reason"));
    }

    private BigDecimal discountedSubtotal() { return subtotal().subtract(discount.amount()).setScale(2, RoundingMode.HALF_UP); }
    private void requireAssessments() {
        if (discount == null || tax == null || discount.revision() != revision || tax.revision() != revision || !discount.invoiceId().equals(id) || !tax.invoiceId().equals(id))
            throw new IllegalStateException("Current discount and tax assessments are required");
    }
    private void ensureNotFinalized() { if (finalized != null) throw new IllegalStateException("Finalized invoice cannot be modified"); }
    private static List<InvoiceLine> validLines(List<InvoiceLine> lines) {
        Objects.requireNonNull(lines, "lines");
        if (lines.isEmpty()) throw new IllegalArgumentException("lines must contain at least one line");
        return List.copyOf(lines);
    }
    private static void requirePercent(BigDecimal p, String name) {
        Objects.requireNonNull(p, name);
        if (p.compareTo(BigDecimal.ZERO) < 0 || p.compareTo(new BigDecimal("100")) > 0) throw new IllegalArgumentException(name + " must be between 0 and 100");
    }
    private static String required(String value, String name) {
        if (value == null || value.isBlank()) throw new IllegalArgumentException(name + " must not be blank");
        return value;
    }
}
