class Batch {
    void send(boolean open, Runnable sender) {
        if (!open) throw new IllegalStateException();
        sender.run();
    }
}
