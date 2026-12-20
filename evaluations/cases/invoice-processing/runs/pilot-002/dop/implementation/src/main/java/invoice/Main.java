package invoice;

import java.math.BigDecimal;
import java.util.List;

public final class Main {
    private Main() {}
    public static void main(String[] args) {
        Invoice invoice = new Invoice("INV-1", "C-1", "USD", List.of(new Invoice.Line("P-1", 2, new BigDecimal("25.00"))));
        invoice.assessDiscount(Invoice.Discount.none());
        invoice.assessTax(Invoice.Tax.taxable(new BigDecimal("8.25")));
        System.out.println("Finalized amount: " + invoice.finalizeInvoice().amount() + " " + invoice.currency());
    }
}
