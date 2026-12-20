package invoice;
@FunctionalInterface
public interface PaymentProvider { PaymentStatus pay(PaymentRequest request); }
