"""Compile fixtures separately and replay archived behavior with a local JDK 21."""
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
EVAL = ROOT / "evaluations"
PILOT = EVAL / "cases/invoice-processing/runs/pilot-002/dop/implementation/src/main/java/invoice"


def main():
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        # Some Java images include the compiler module without the javac binary.
        compiler = base / "Compile.java"
        compiler.write_text("""class Compile {
    public static void main(String[] args) {
        if (Runtime.version().feature() != 21) throw new IllegalStateException("Use Java 21");
        System.exit(javax.tools.ToolProvider.getSystemJavaCompiler().run(null, null, null, args));
    }
}
""")
        javac = ["javac", "--release", "21"] if shutil.which("javac") else ["java", compiler]
        sources = []
        for i, folder in enumerate(sorted((EVAL / "probes").glob("*/"))):
            if not folder.is_dir():
                continue
            for name in ("Example.java", "prompt.md", "expectations.md"):
                assert (folder / name).read_text().strip(), folder
            source = base / f"fixture{i}" / "Example.java"
            source.parent.mkdir()
            source.write_text(f"package fixture{i};\n" + (folder / "Example.java").read_text())
            sources.append(source)
        if not sources:
            raise RuntimeError("No review fixtures found")
        print(f"Compiling {len(sources)} review fixtures", flush=True)
        guide = (ROOT / "skills/data-oriented-java/references/mutability.md").read_text()
        example, = [block.split("```")[0] for block in guide.split("```java\n")[1:]
                    if block.startswith("record Document(") and "clone()" in block.split("```")[0]]
        document = base / "Document.java"
        document.write_text(example + """
class CopyCheck {
    public static void main(String[] args) {
        byte[] input = {1};
        var original = new Document(input);
        input[0] = 2;
        original.content()[0] = 3;
        var copy = new Document(original.content());
        if (copy.content()[0] != 1 || !original.equals(copy) || original.hashCode() != copy.hashCode())
            throw new AssertionError("Broken document snapshot or copy contract");
    }
}
""")
        subprocess.run([*javac, "-d", base, document, *sources,
                        *PILOT.glob("*.java"), Path(__file__).with_name("PilotChecks.java")], check=True)
        for check in ("CopyCheck", "PilotChecks"):
            subprocess.run(["java", "-cp", base, check], check=True)


if __name__ == "__main__":
    main()
