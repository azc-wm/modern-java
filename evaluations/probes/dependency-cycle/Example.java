class Billing {
    boolean ready(Purchasing po) { return po.approved(); }
    int total() { return 50; }
}
class Purchasing {
    boolean approved() { return true; }
    boolean matches(Billing bill) { return bill.total() == 50; }
}
