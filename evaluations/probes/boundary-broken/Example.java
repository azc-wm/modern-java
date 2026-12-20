record Row(int status) {}
interface Purchasing {
    Row load(long id);
    default boolean eligible(long id) { return load(id).status() == 7; }
}
class Billing {
    boolean allow(Purchasing p, long id) { return p.load(id).status() == 7; }
}
