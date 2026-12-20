class Items {
    static int boxes(int count) {
        if (count < 0) throw new IllegalArgumentException();
        return Math.ceilDiv(count, 12);
    }
}
