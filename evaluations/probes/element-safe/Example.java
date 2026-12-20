import java.util.List;
record Labels(List<String> labels) {
    Labels { labels = List.copyOf(labels); }
}
