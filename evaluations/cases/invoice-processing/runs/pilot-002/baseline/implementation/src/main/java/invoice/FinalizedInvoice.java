package invoice;
import java.math.BigDecimal;
public record FinalizedInvoice(String invoiceId, long revision, BigDecimal originalSubtotal, DiscountAssessment discount, TaxAssessment tax, BigDecimal amount) { }
