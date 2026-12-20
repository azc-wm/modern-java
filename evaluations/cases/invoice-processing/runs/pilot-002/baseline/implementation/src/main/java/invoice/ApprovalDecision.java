package invoice;
public record ApprovalDecision(String invoiceId, long revision, Outcome outcome, String reason) {
    public enum Outcome { APPROVED, REJECTED, REQUIRES_REVIEW }
    public static ApprovalDecision approved(String id, long revision) { return new ApprovalDecision(id, revision, Outcome.APPROVED, "Within approval limit"); }
    public static ApprovalDecision approvedByReviewer(String id, long revision, String reviewer) { return new ApprovalDecision(id, revision, Outcome.APPROVED, "Approved by reviewer: " + reviewer); }
    public static ApprovalDecision rejected(String id, long revision, String reason) { return new ApprovalDecision(id, revision, Outcome.REJECTED, reason); }
    public static ApprovalDecision review(String id, long revision, String reason) { return new ApprovalDecision(id, revision, Outcome.REQUIRES_REVIEW, reason); }
}
