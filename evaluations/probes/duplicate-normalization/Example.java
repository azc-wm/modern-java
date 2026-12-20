import java.util.*;
class Importer {
    List<String> accept(List<String> ids) {
        return ids.stream().distinct().toList();
    }
}
