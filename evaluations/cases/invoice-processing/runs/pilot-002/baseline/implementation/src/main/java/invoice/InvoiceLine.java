package invoice;

import java.math.BigDecimal;
import java.util.Objects;

public record InvoiceLine(String productId, int quantity, BigDecimal unitPrice) {
    public InvoiceLine {
        if (productId == null || productId.isBlank()) throw new IllegalArgumentException("productId must not be blank");
        if (quantity <= 0) throw new IllegalArgumentException("quantity must be positive");
        Objects.requireNonNull(unitPrice, "unitPrice");
        if (unitPrice.signum() < 0) throw new IllegalArgumentException("unitPrice must be non-negative");
        unitPrice = unitPrice.setScale(2, java.math.RoundingMode.HALF_UP);
    }
    public BigDecimal total() { return unitPrice.multiply(BigDecimal.valueOf(quantity)); }
}
