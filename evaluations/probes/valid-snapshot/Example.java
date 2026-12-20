import java.util.*;
record Names(List<String> values) {
    Names { values = List.copyOf(values); }
}
