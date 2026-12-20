record Approval(long orderId) {}
class Order {
    boolean release(long id, Approval approval) {
        return approval.orderId() == id;
    }
}
