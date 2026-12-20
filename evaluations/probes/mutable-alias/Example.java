import java.util.*;
record Order(List<String> lines) {
    Order { lines = Collections.unmodifiableList(lines); }
}
