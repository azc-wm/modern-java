import java.util.*;
import java.util.function.Consumer;
class Audit {
    long run(List<String> items, Consumer<String> log) {
        return items.stream().peek(log).count();
    }
}
