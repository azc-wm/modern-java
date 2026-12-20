import java.util.*;
record Team(List<String> names) {
    Team { names = Collections.unmodifiableList(new ArrayList<>(names)); }
}
