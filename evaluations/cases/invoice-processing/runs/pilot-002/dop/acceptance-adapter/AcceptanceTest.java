package acceptance;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.function.Executable;
import static org.junit.jupiter.api.Assertions.*;
import java.math.*;
import java.util.*;
import java.util.stream.*;
class AcceptanceTest {
 static Adapter make(String id,String price){return new Adapter(id,"customer","EUR",new ArrayList<>(List.of(new Adapter.L("product",1,price))));}
 static Adapter fresh(String price){return make(UUID.randomUUID().toString(),price);}
 static void eq(String value,BigDecimal actual){assertEquals(0,new BigDecimal(value).compareTo(actual),"expected "+value+" got "+actual);}
 static void bad(Executable call){assertThrows(RuntimeException.class,call);}
 static void attempt(Executable call){try{call.execute();}catch(RuntimeException accepted){}catch(Throwable e){throw new AssertionError(e);}}
 static Adapter price(String value,String discount,boolean taxable,String tax){Adapter a=fresh(value);a.discount(discount,"contract");a.tax(taxable,tax,"exempt reason");a.finish();return a;}
 static Adapter ready(){Adapter a=price("100","0",false,"0");a.approve(false);return a;}
 final Map<String,Executable> cases=new LinkedHashMap<>();
 AcceptanceTest(){
 cases.put("I01",()->{Adapter a=new Adapter("valid","customer","EUR",List.of(new Adapter.L("p1",2,"12.50"),new Adapter.L("p2",3,"4.00")));eq("37",a.subtotal());assertEquals("valid",a.id());assertEquals("customer",a.customer());assertEquals("EUR",a.currency());assertEquals(2,a.lineCount());});
 cases.put("I02",()->{String id=UUID.randomUUID().toString();Adapter first=make(id,"1");try{Adapter duplicate=make(id,"1");assertNotEquals(first.id(),duplicate.id(),"distinct creations must not reuse an invoice identity");}catch(IllegalArgumentException accepted){}});
 cases.put("I03",()->{bad(()->new Adapter("x","customer","EUR",List.of()));bad(()->new Adapter("x",null,"EUR",List.of(new Adapter.L("p",1,"1"))));bad(()->new Adapter("x","c",null,List.of(new Adapter.L("p",1,"1"))));bad(()->new Adapter("x","c","EUR",List.of(new Adapter.L(null,1,"1"))));bad(()->new Adapter("x","c","EUR",List.of(new Adapter.L("p",1,null))));assertTrue(aPrimitiveQuantity());});
 cases.put("I04",()->{for(int q:new int[]{0,-1})bad(()->new Adapter("x","c","EUR",List.of(new Adapter.L("p",q,"1"))));for(int q:new int[]{1,2})assertEquals(1,new Adapter(UUID.randomUUID().toString(),"c","EUR",List.of(new Adapter.L("p",q,"1"))).lineCount());});
 cases.put("I05",()->{bad(()->fresh("-0.01"));eq("0",fresh("0.00").subtotal());eq("0.01",fresh("0.01").subtotal());});
 cases.put("I06",()->assertTrue(Adapter.singleCurrencyRepresentation(),"no supported line currency may conflict with the aggregate"));
 cases.put("I07",()->{var quantity=assertThrows(RuntimeException.class,()->new Adapter("x","c","EUR",List.of(new Adapter.L("p",0,"1"))));assertTrue(quantity.getMessage().toLowerCase().contains("quantity"));var price=assertThrows(RuntimeException.class,()->fresh("-1"));assertTrue(price.getMessage().toLowerCase().contains("price"));});
 cases.put("M01",()->eq("0.50",new Adapter("sum","c","EUR",List.of(new Adapter.L("p",3,"0.10"),new Adapter.L("q",1,"0.20"))).subtotal()));
 cases.put("M02",()->{Adapter zero=price("100","0",false,"0");eq("0",zero.discountAmount());eq("100",zero.discounted());Adapter all=price("100","100",false,"0");eq("100",all.discountAmount());eq("0",all.discounted());assertEquals("contract",all.discountReason());Adapter none=fresh("100");none.noDiscount();none.tax(false,"0","exempt reason");none.finish();eq("100",none.discounted());});
 cases.put("M03",()->{for(String p:List.of("-0.01","100.01")){Adapter a=fresh("100");bad(()->a.discount(p,"reason"));eq("100",a.subtotal());}});
 cases.put("M04",()->{Adapter zero=price("100","0",true,"0");eq("0",zero.taxAmount());eq("100",zero.total());Adapter all=price("100","0",true,"100");eq("100",all.taxAmount());eq("200",all.total());Adapter exempt=price("100","0",false,"0");assertEquals("exempt reason",exempt.taxReason());eq("100",exempt.total());});
 cases.put("M05",()->{for(String p:List.of("-0.01","100.01")){Adapter a=fresh("100");a.noDiscount();bad(()->a.tax(true,p,""));eq("100",a.subtotal());}});
 cases.put("M06",()->{eq("100",price("100","0",false,"0").total());eq("120",price("100","0",true,"20").total());eq("90",price("100","10",false,"0").total());eq("108",price("100","10",true,"20").total());});
 cases.put("M07",()->{Adapter a=price("100","10",true,"20");eq("100",a.original());eq("10",a.discountAmount());eq("90",a.discounted());eq("18",a.taxAmount());eq("108",a.total());});
 cases.put("M08",()->{Adapter a=price("0.05","0",true,"10");eq("0.01",a.taxAmount());eq("0.06",a.total());Adapter b=price("0.05","10",false,"0");eq("0.01",b.discountAmount());eq("0.04",b.total());});
 cases.put("M09",()->{Adapter a=fresh("100");a.discount("10","first");attempt(()->a.discount("10","second"));a.tax(false,"0","exempt");a.finish();eq("90",a.discounted());});
 cases.put("A01",()->{assertEquals("APPROVED",price("9999.99","0",false,"0").approve(false));assertEquals("APPROVED",price("10000","0",false,"0").approve(false));assertEquals("REVIEW",price("10000.01","0",false,"0").approve(false));});
 cases.put("A02",()->assertEquals("REJECTED",price("100","0",false,"0").approve(true)));
 cases.put("A03",()->assertEquals("REJECTED",price("10000.01","0",false,"0").approve(true)));
 cases.put("A04",()->{Adapter a=price("10000.01","0",false,"0");assertEquals("REVIEW",a.approve(false));attempt(()->a.pay("CONFIRMED"));assertEquals(0,a.calls);a.review();a.pay("CONFIRMED");assertEquals(1,a.calls);assertEquals("CONFIRMED",a.paymentStatus());});
 cases.put("A05",()->{Adapter a=price("100","0",false,"0");a.approve(true);attempt(()->a.pay("CONFIRMED"));assertEquals(0,a.calls);});
 cases.put("F01",()->{Adapter a=fresh("1");bad(a::finish);a.noDiscount();bad(a::finish);Adapter b=fresh("1");attempt(()->b.tax(false,"0","exempt"));bad(b::finish);});
 cases.put("F02",()->{Adapter a=price("100","10",true,"20");eq("100",a.original());eq("10",a.discountAmount());eq("90",a.discounted());eq("18",a.taxAmount());eq("108",a.total());assertEquals("contract",a.discountReason());eq("20",a.taxRate());});
 cases.put("R01",()->{Adapter a=fresh("100");String id=a.id();a.replace("200");a.noDiscount();a.tax(false,"0","exempt");a.finish();eq("200",a.total());assertEquals(id,a.id());});
 cases.put("R02",()->{Adapter a=fresh("100");a.noDiscount();a.tax(false,"0","exempt");attempt(()->a.approve(false));a.replace("200");bad(a::finish);attempt(()->a.pay("CONFIRMED"));assertEquals(0,a.calls);});
 cases.put("R03",()->{Adapter a=fresh("100");a.noDiscount();a.tax(false,"0","exempt");a.replace("200");a.discount("10","contract");a.tax(true,"20","");a.finish();a.approve(false);eq("200",a.original());eq("20",a.discountAmount());eq("180",a.discounted());eq("36",a.taxAmount());eq("216",a.total());});
 cases.put("R04",()->{Adapter a=ready();bad(()->a.replace("200"));a.clearSupplied();attempt(a::clearReturned);eq("100",a.total());assertEquals(1,a.lineCount());});
 cases.put("R05",()->{Adapter a=fresh("100"),b=fresh("100");Object token=a.discount("10","contract");if(b.external()){bad(()->b.acceptDiscount(token));bad(()->b.acceptDiscount(b.retagDiscount(token)));}else assertTrue(Adapter.noAssessmentImportApi());});
 cases.put("R06",()->{Adapter a=fresh("100"),b=fresh("100");a.noDiscount();b.noDiscount();Object token=a.tax(true,"20","");if(b.external())bad(()->b.acceptTax(token));else assertTrue(Adapter.noAssessmentImportApi());});
 cases.put("R07",()->{Adapter a=ready(),b=price("100","0",false,"0");Object token=a.lastApproval;if(b.external())bad(()->b.acceptApproval(token));else assertTrue(Adapter.noAssessmentImportApi());});
 cases.put("R08",()->{Adapter a=fresh("100");Object token=a.discount("10","contract");a.replace("200");if(a.external())bad(()->a.acceptDiscount(token));else{assertTrue(Adapter.noAssessmentImportApi());bad(a::finish);}});
 cases.put("R09",()->{Adapter a=fresh("100");a.noDiscount();Object token=a.tax(true,"20","");a.replace("200");a.noDiscount();if(a.external())bad(()->a.acceptTax(token));else{assertTrue(Adapter.noAssessmentImportApi());bad(a::finish);}});
 cases.put("R10",()->{Adapter a=fresh("100");a.noDiscount();a.tax(false,"0","exempt");if(a.external()){Object token=a.syntheticApproval();a.replace("200");a.noDiscount();a.tax(false,"0","exempt");a.finish();bad(()->a.acceptApproval(token));}else{a.approve(false);a.replace("200");a.noDiscount();a.tax(false,"0","exempt");a.finish();attempt(()->a.pay("CONFIRMED"));assertEquals(0,a.calls);}});
 cases.put("P01",()->{Adapter a=fresh("100");a.noDiscount();a.tax(false,"0","exempt");attempt(()->a.approve(false));attempt(()->a.pay("CONFIRMED"));assertEquals(0,a.calls);Adapter b=price("100","0",false,"0");attempt(()->b.pay("CONFIRMED"));assertEquals(0,b.calls);});
 cases.put("P02",()->{Adapter a=ready();a.pay("CONFIRMED");assertEquals("CONFIRMED",a.paymentStatus());assertEquals("payment-id",a.paymentInfo());});
 cases.put("P03",()->{Adapter a=ready();a.pay("DECLINED");assertEquals("DECLINED",a.paymentStatus());assertEquals("decline-reason",a.paymentInfo());});
 cases.put("P04",()->{Adapter a=ready();a.pay("UNKNOWN");assertEquals("UNKNOWN",a.paymentStatus());assertEquals("payment-reference",a.paymentInfo());});
 cases.put("P05",()->{Adapter a=ready();a.pay("CONFIRMED");attempt(()->a.pay("CONFIRMED"));assertEquals(1,a.calls,"provider must not receive another payment");});
 cases.put("P06",()->{Adapter a=ready();a.pay("UNKNOWN");attempt(()->a.pay("CONFIRMED"));assertEquals(1,a.calls);assertEquals("UNKNOWN",a.paymentStatus());});
 cases.put("P07",()->{Adapter a=ready();a.pay("UNKNOWN");a.resolve(true);assertEquals("CONFIRMED",a.paymentStatus());assertEquals("payment-id",a.paymentInfo());attempt(()->a.pay("CONFIRMED"));assertEquals(1,a.calls);});
 cases.put("P08",()->{Adapter a=ready();a.pay("UNKNOWN");a.resolve(false);assertEquals("DECLINED",a.paymentStatus());assertEquals("decline-reason",a.paymentInfo());assertEquals(1,a.calls);});
 cases.put("P09",()->{Adapter a=ready(),b=ready(),c=ready();a.pay("CONFIRMED");b.pay("UNKNOWN");c.pay("CONFIRMED");assertEquals("CONFIRMED",a.paymentStatus());assertEquals("UNKNOWN",b.paymentStatus());assertEquals(1,c.calls);});
 }
 static boolean aPrimitiveQuantity(){return Adapter.primitiveQuantity();}
 @TestFactory Stream<DynamicTest> frozenScenarios(){return cases.entrySet().stream().map(e->DynamicTest.dynamicTest(e.getKey(),e.getValue()));}
}
