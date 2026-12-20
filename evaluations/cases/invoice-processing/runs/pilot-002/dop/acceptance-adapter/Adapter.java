package acceptance;
import invoice.*; import java.math.*; import java.util.*;
class Adapter {
 record L(String product,int quantity,String price){}
 static BigDecimal d(String x){return x==null?null:new BigDecimal(x);}
 final Invoice invoice;final List<Invoice.Line> supplied;int calls;Object lastApproval;
 Adapter(String id,String customer,String currency,List<L> lines){supplied=new ArrayList<>();for(L l:lines)supplied.add(new Invoice.Line(l.product(),l.quantity(),d(l.price())));invoice=new Invoice(id,customer,currency,supplied);}
 String id(){return invoice.id();}String customer(){return invoice.customerId();}String currency(){return invoice.currency();}int lineCount(){return invoice.lines().size();}BigDecimal subtotal(){return invoice.subtotal();}
 Object discount(String p,String reason){return invoice.assessDiscount(Invoice.Discount.applies(d(p),reason));}void noDiscount(){invoice.assessDiscount(Invoice.Discount.none());}Object tax(boolean b,String r,String reason){return invoice.assessTax(new Invoice.Tax(b,d(r),reason));}void finish(){invoice.finalizeInvoice();}
 String approve(boolean blocked){var a=invoice.evaluateApproval(blocked);lastApproval=a;return a.value() instanceof Invoice.Approved?"APPROVED":a.value() instanceof Invoice.Rejected?"REJECTED":"REVIEW";}void review(){invoice.approveAfterReview("reviewer");}
 BigDecimal original(){return invoice.finalized().subtotal();}BigDecimal discounted(){return invoice.finalized().discountedSubtotal();}BigDecimal discountAmount(){return original().subtract(discounted());}BigDecimal taxAmount(){return invoice.finalized().taxAmount();}BigDecimal total(){return invoice.finalized().amount();}String discountReason(){return invoice.finalized().discount().reason();}String taxReason(){return invoice.finalized().tax().exemptionReason();}BigDecimal taxRate(){return invoice.finalized().tax().rate();}
 void replace(String price){invoice.replaceLines(new ArrayList<>(List.of(new Invoice.Line("product",1,d(price)))));}void clearSupplied(){supplied.clear();}void clearReturned(){invoice.lines().clear();}
 void pay(String outcome){new InvoiceService((id,currency,amount)->{calls++;return switch(outcome){case "CONFIRMED"->new Invoice.Confirmed("payment-id");case "DECLINED"->new Invoice.Declined("decline-reason");default->new Invoice.Unknown("payment-reference");};}).pay(invoice);}
 void resolve(boolean confirmed){invoice.resolveUnknown(confirmed?new Invoice.Confirmed("payment-id"):new Invoice.Declined("decline-reason"));}
 String paymentStatus(){return invoice.payment()==null?"NONE":invoice.payment().getClass().getSimpleName().toUpperCase();}String paymentInfo(){return switch(invoice.payment()){case Invoice.Confirmed p->p.paymentId();case Invoice.Declined p->p.reason();case Invoice.Unknown p->p.reference();case null->"";};}
 boolean external(){return true;}static boolean noAssessmentImportApi(){return false;}
 @SuppressWarnings("unchecked") void acceptDiscount(Object o){invoice.acceptDiscount((Invoice.Assessment<Invoice.Discount>)o);}@SuppressWarnings("unchecked") void acceptTax(Object o){invoice.acceptTax((Invoice.Assessment<Invoice.Tax>)o);}@SuppressWarnings("unchecked") void acceptApproval(Object o){invoice.acceptApproval((Invoice.Assessment<Invoice.Approval>)o);}
 @SuppressWarnings("unchecked") Object retagDiscount(Object o){var foreign=(Invoice.Assessment<Invoice.Discount>)o;return new Invoice.Assessment<>(invoice.id(),invoice.revision(),foreign.value());}
 Object syntheticApproval(){return new Invoice.Assessment<>(invoice.id(),invoice.revision(),new Invoice.Approved());}
 static boolean primitiveQuantity(){return Arrays.stream(Invoice.Line.class.getRecordComponents()).anyMatch(c->c.getName().equals("quantity")&&c.getType()==int.class);}
 static boolean singleCurrencyRepresentation(){return Arrays.stream(Invoice.Line.class.getRecordComponents()).noneMatch(c->c.getName().toLowerCase().contains("currency"))&&Arrays.stream(Invoice.class.getDeclaredFields()).anyMatch(f->f.getName().equals("currency"));}
}
