package acceptance;
import invoice.*; import java.math.*; import java.util.*;
class Adapter {
 record L(String product,int quantity,String price){}
 static BigDecimal d(String x){return x==null?null:new BigDecimal(x);}
 final Invoice invoice; final List<InvoiceLine> supplied; int calls; Object lastApproval;
 Adapter(String id,String customer,String currency,List<L> lines){ supplied=new ArrayList<>();for(L l:lines)supplied.add(new InvoiceLine(l.product(),l.quantity(),d(l.price())));invoice=new Invoice(id,customer,currency==null?null:Currency.getInstance(currency),supplied); }
 String id(){return invoice.id();} String customer(){return invoice.customerId();} String currency(){return invoice.currency().getCurrencyCode();}int lineCount(){return invoice.lines().size();}BigDecimal subtotal(){return invoice.subtotal();}
 Object discount(String p,String reason){return invoice.assessDiscount(d(p),reason);}void noDiscount(){discount("0","");}Object tax(boolean b,String r,String reason){return invoice.assessTax(b,d(r),reason);}void finish(){invoice.finalizeInvoice();}
 String approve(boolean blocked){var a=invoice.evaluateApproval(blocked);lastApproval=a;return a.outcome()==ApprovalDecision.Outcome.REQUIRES_REVIEW?"REVIEW":a.outcome().name();}void review(){invoice.approveAfterReview("reviewer");}
 BigDecimal original(){return invoice.finalized().originalSubtotal();}BigDecimal discounted(){return original().subtract(invoice.finalized().discount().amount());}BigDecimal discountAmount(){return invoice.finalized().discount().amount();}BigDecimal taxAmount(){return invoice.finalized().tax().amount();}BigDecimal total(){return invoice.finalized().amount();}String discountReason(){return invoice.finalized().discount().reason();}String taxReason(){return invoice.finalized().tax().reason();}BigDecimal taxRate(){return invoice.finalized().tax().rate();}
 void replace(String price){invoice.modifyLines(new ArrayList<>(List.of(new InvoiceLine("product",1,d(price)))));}void clearSupplied(){supplied.clear();}void clearReturned(){invoice.lines().clear();}
 void pay(String outcome){invoice.submitPayment(request->{calls++;return switch(outcome){case "CONFIRMED"->new PaymentStatus.Confirmed("payment-id");case "DECLINED"->new PaymentStatus.Declined("decline-reason");default->new PaymentStatus.Unknown("payment-reference");};});}
 void resolve(boolean confirmed){if(confirmed)invoice.resolveUnknownAsConfirmed("payment-id");else invoice.resolveUnknownAsDeclined("decline-reason");}
 String paymentStatus(){return invoice.paymentStatus().getClass().getSimpleName().toUpperCase();}String paymentInfo(){return switch(invoice.paymentStatus()){case PaymentStatus.Confirmed p->p.paymentId();case PaymentStatus.Declined p->p.reason();case PaymentStatus.Unknown p->p.reference();default->"";};}
 boolean external(){return !noAssessmentImportApi();}
 static boolean noAssessmentImportApi(){return Arrays.stream(Invoice.class.getMethods()).flatMap(m->Arrays.stream(m.getParameterTypes())).noneMatch(t->t==DiscountAssessment.class||t==TaxAssessment.class||t==ApprovalDecision.class);}
 void acceptDiscount(Object o){throw new UnsupportedOperationException("adapter has no production import method to call");}void acceptTax(Object o){throw new UnsupportedOperationException();}void acceptApproval(Object o){throw new UnsupportedOperationException();}Object retagDiscount(Object o){throw new UnsupportedOperationException();}Object syntheticApproval(){throw new UnsupportedOperationException();}
 static boolean primitiveQuantity(){return Arrays.stream(InvoiceLine.class.getRecordComponents()).anyMatch(c->c.getName().equals("quantity")&&c.getType()==int.class);}
 static boolean singleCurrencyRepresentation(){return Arrays.stream(InvoiceLine.class.getRecordComponents()).noneMatch(c->c.getType()==Currency.class)&&Arrays.stream(Invoice.class.getDeclaredFields()).anyMatch(f->f.getType()==Currency.class);}
}
