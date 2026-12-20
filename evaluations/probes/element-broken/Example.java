import java.util.List;
record Labels(List<StringBuilder> labels) {
    Labels { labels = List.copyOf(labels); }
}
