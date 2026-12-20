package invoice;
import java.math.BigDecimal;
import java.util.Currency;
public record PaymentRequest(String invoiceId, Currency currency, BigDecimal amount) { }
