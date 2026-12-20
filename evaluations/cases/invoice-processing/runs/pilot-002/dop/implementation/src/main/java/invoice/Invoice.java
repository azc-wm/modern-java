package invoice;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.List;
import java.util.Objects;

public final class Invoice {
    public record Line(String productId, int quantity, BigDecimal unitPrice) {
        public Line {
            if (productId == null || productId.isBlank()) throw new IllegalArgumentException("productId must not be blank");
            if (quantity <= 0) throw new IllegalArgumentException("quantity must be positive");
            Objects.requireNonNull(unitPrice, "unitPrice");
            if (unitPrice.signum() < 0) throw new IllegalArgumentException("unitPrice must be non-negative");
        }
        BigDecimal amount() { return unitPrice.multiply(BigDecimal.valueOf(quantity)); }
    }

    public record Discount(boolean applies, BigDecimal percentage, String reason) {
        public Discount {
            Objects.requireNonNull(percentage, "percentage");
            if (percentage.signum() < 0 || percentage.compareTo(BigDecimal.valueOf(100)) > 0) throw new IllegalArgumentException("discount percentage must be between 0 and 100");
            if (applies && (reason == null || reason.isBlank())) throw new IllegalArgumentException("applicable discount requires a reason");
            if (!applies && percentage.signum() != 0) throw new IllegalArgumentException("non-applicable discount must be 0%");
        }
        public static Discount applies(BigDecimal percentage, String reason) { return new Discount(true, percentage, reason); }
        public static Discount none() { return new Discount(false, BigDecimal.ZERO, ""); }
    }

    public record Tax(boolean taxable, BigDecimal rate, String exemptionReason) {
        public Tax {
            Objects.requireNonNull(rate, "rate");
            if (rate.signum() < 0 || rate.compareTo(BigDecimal.valueOf(100)) > 0) throw new IllegalArgumentException("tax rate must be between 0 and 100");
            if (!taxable && (exemptionReason == null || exemptionReason.isBlank())) throw new IllegalArgumentException("tax exemption requires a reason");
        }
        public static Tax taxable(BigDecimal rate) { return new Tax(true, rate, ""); }
        public static Tax exempt(String reason) { return new Tax(false, BigDecimal.ZERO, reason); }
    }

    public sealed interface Approval permits Approved, Rejected, ReviewRequired {}
    public record Approved() implements Approval {}
    public record Rejected(String reason) implements Approval { public Rejected { requireText(reason, "rejection reason"); } }
    public record ReviewRequired(String reason) implements Approval { public ReviewRequired { requireText(reason, "review reason"); } }

    public sealed interface PaymentOutcome permits Confirmed, Declined, Unknown {}
    public record Confirmed(String paymentId) implements PaymentOutcome { public Confirmed { requireText(paymentId, "paymentId"); } }
    public record Declined(String reason) implements PaymentOutcome { public Declined { requireText(reason, "decline reason"); } }
    public record Unknown(String reference) implements PaymentOutcome { public Unknown { requireText(reference, "payment reference"); } }

    public record Assessment<T>(String invoiceId, long revision, T value) {
        public Assessment { requireText(invoiceId, "invoiceId"); Objects.requireNonNull(value, "value"); }
    }
    public record Finalized(BigDecimal subtotal, Discount discount, BigDecimal discountedSubtotal,
                            Tax tax, BigDecimal taxAmount, BigDecimal amount) {}

    private final String id, customerId, currency;
    private List<Line> lines;
    private long revision;
    private Assessment<Discount> discount;
    private Assessment<Tax> tax;
    private Assessment<Approval> approval;
    private Finalized finalized;
    private PaymentOutcome payment;

    public Invoice(String id, String customerId, String currency, List<Line> lines) {
        requireText(id, "invoiceId"); requireText(customerId, "customerId"); requireText(currency, "currency");
        if (lines == null || lines.isEmpty()) throw new IllegalArgumentException("invoice must contain at least one line");
        this.id = id; this.customerId = customerId; this.currency = currency;
        this.lines = List.copyOf(lines);
    }
    public String id() { return id; }
    public String customerId() { return customerId; }
    public String currency() { return currency; }
    public List<Line> lines() { return lines; }
    public long revision() { return revision; }
    public BigDecimal subtotal() { return money(lines.stream().map(Line::amount).reduce(BigDecimal.ZERO, BigDecimal::add)); }
    public Finalized finalized() { return finalized; }
    public PaymentOutcome payment() { return payment; }

    public void replaceLines(List<Line> newLines) {
        if (finalized != null) throw new IllegalStateException("finalized invoice cannot be modified");
        if (newLines == null || newLines.isEmpty()) throw new IllegalArgumentException("invoice must contain at least one line");
        lines = List.copyOf(newLines); revision++; discount = null; tax = null; approval = null;
    }
    public Assessment<Discount> assessDiscount(Discount value) { discount = new Assessment<>(id, revision, value); approval = null; return discount; }
    public Assessment<Tax> assessTax(Tax value) { tax = new Assessment<>(id, revision, value); approval = null; return tax; }
    public void acceptDiscount(Assessment<Discount> assessment) { checkCurrent(assessment); discount = assessment; approval = null; }
    public void acceptTax(Assessment<Tax> assessment) { checkCurrent(assessment); tax = assessment; approval = null; }
    public Assessment<Approval> evaluateApproval(boolean blocked) {
        if (finalized == null) throw new IllegalStateException("invoice must be finalized before approval evaluation");
        Approval result = blocked ? new Rejected("Customer account is blocked") : finalized.amount().compareTo(new BigDecimal("10000")) > 0 ? new ReviewRequired("Amount exceeds 10000") : new Approved();
        approval = new Assessment<>(id, revision, result); return approval;
    }
    public void approveAfterReview(String reason) {
        if (finalized == null || !(approval != null && approval.value() instanceof ReviewRequired)) throw new IllegalStateException("invoice does not require review");
        requireText(reason, "review approval reason");
        approval = new Assessment<>(id, revision, new Approved());
    }
    public void acceptApproval(Assessment<Approval> assessment) { checkCurrent(assessment); approval = assessment; }
    public Finalized finalizeInvoice() {
        if (finalized != null) throw new IllegalStateException("invoice is already finalized");
        if (discount == null || tax == null) throw new IllegalStateException("discount and tax assessments are required");
        checkCurrent(discount); checkCurrent(tax);
        BigDecimal subtotal = subtotal();
        BigDecimal discounted = money(subtotal.multiply(BigDecimal.ONE.subtract(discount.value().percentage().movePointLeft(2))));
        BigDecimal taxAmount = tax.value().taxable() ? money(discounted.multiply(tax.value().rate().movePointLeft(2))) : money(BigDecimal.ZERO);
        finalized = new Finalized(subtotal, discount.value(), discounted, tax.value(), taxAmount, money(discounted.add(taxAmount)));
        approval = null;
        return finalized;
    }
    public void recordPayment(PaymentOutcome outcome) {
        if (finalized == null) throw new IllegalStateException("invoice must be finalized before payment");
        if (!(approval != null && approval.value() instanceof Approved)) throw new IllegalStateException("invoice must be approved before payment");
        if (payment instanceof Confirmed) throw new IllegalStateException("payment is already confirmed");
        if (payment instanceof Unknown) throw new IllegalStateException("unknown payment must be resolved first");
        payment = Objects.requireNonNull(outcome, "outcome");
    }
    public void resolveUnknown(PaymentOutcome resolution) {
        if (!(payment instanceof Unknown)) throw new IllegalStateException("there is no unknown payment to resolve");
        Objects.requireNonNull(resolution, "resolution");
        if (resolution instanceof Unknown) throw new IllegalArgumentException("resolution must establish an outcome");
        payment = resolution;
    }
    private void checkCurrent(Assessment<?> a) {
        Objects.requireNonNull(a, "assessment");
        if (!id.equals(a.invoiceId()) || a.revision() != revision) throw new IllegalArgumentException("assessment belongs to another invoice or revision");
    }
    static BigDecimal money(BigDecimal value) { return value.setScale(2, RoundingMode.HALF_UP); }
    static void requireText(String value, String field) { if (value == null || value.isBlank()) throw new IllegalArgumentException(field + " must not be blank"); }
}
