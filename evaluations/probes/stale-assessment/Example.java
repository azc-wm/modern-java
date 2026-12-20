class Invoice {
    record Decision(int revision, boolean allowed) {}
    int revision;
    Decision current;
    Decision evaluate(boolean blocked) {
        return current = new Decision(revision, !blocked);
    }
    boolean payable(Decision d) {
        return d.revision() == revision && d.allowed();
    }
}
