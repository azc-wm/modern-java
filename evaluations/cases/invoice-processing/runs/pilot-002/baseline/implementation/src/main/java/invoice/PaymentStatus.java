package invoice;
public sealed interface PaymentStatus permits PaymentStatus.NotSubmitted, PaymentStatus.Confirmed, PaymentStatus.Declined, PaymentStatus.Unknown {
    record NotSubmitted() implements PaymentStatus { }
    record Confirmed(String paymentId) implements PaymentStatus { }
    record Declined(String reason) implements PaymentStatus { }
    record Unknown(String reference) implements PaymentStatus { }
    static PaymentStatus notSubmitted() { return new NotSubmitted(); }
}
