class Batch {
    void send(boolean open, Runnable sender) {
        sender.run();
        if (!open) throw new IllegalStateException();
    }
}
