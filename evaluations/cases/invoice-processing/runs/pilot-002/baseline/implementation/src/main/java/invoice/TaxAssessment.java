package invoice;
import java.math.BigDecimal;
public record TaxAssessment(String invoiceId, long revision, boolean taxable, BigDecimal rate, BigDecimal amount, String reason) { }
