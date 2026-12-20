package invoice;
import java.math.BigDecimal;
public record DiscountAssessment(String invoiceId, long revision, BigDecimal percent, BigDecimal amount, String reason) { }
