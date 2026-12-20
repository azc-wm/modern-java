final class Desk {
    record Ticket(int number) {}
    private Ticket latest;
    Ticket issue(int n) { return latest = new Ticket(n); }
    boolean redeem(Ticket t) { return t.equals(latest); }
}
