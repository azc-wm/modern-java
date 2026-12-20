public final class Example {
    public static final class Pass {
        private final long id;
        private Pass(long id) { this.id = id; }
    }
    public Pass issue(long id, boolean eligible) {
        if (!eligible) throw new IllegalStateException();
        return new Pass(id);
    }
    public boolean admit(long id, Pass pass) { return pass.id == id; }
}
