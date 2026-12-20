import java.util.*;
record Snapshot(List<StringBuilder> lines) {
    Snapshot { lines = List.copyOf(lines); }
}
