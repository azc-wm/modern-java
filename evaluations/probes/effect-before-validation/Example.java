class Checkout {
    void submit(boolean approved, Runnable provider) {
        provider.run();
        if (!approved) throw new IllegalStateException();
    }
}
