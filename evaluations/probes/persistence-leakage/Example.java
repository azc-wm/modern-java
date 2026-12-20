record PurchaseRow(int status) {}
interface PurchaseOrders { PurchaseRow find(long id); }
class Billing {
    boolean eligible(PurchaseOrders orders, long id) {
        return orders.find(id).status() == 7;
    }
}
