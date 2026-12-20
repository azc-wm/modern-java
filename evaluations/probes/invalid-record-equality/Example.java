record Document(byte[] content) {
    Document { content = content.clone(); }
    public byte[] content() { return content.clone(); }
}
