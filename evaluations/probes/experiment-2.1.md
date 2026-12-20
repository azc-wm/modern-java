# L1 entrypoint comparison

Freeze this plan before generation. Re-run the twelve original prompts and six matched pairs with independent sessions. Within each pair, the public task is identical and the implementation changes. Keep filenames, labels and expectations hidden. The safe variants and original valid-snapshot and unnecessary-abstraction are controls.

Use the original baseline, v1 (b7a3bb7), v2 (117dcf3) and current v2.1 where available. No v1 for the two idioms cases. Route boundary to architecture and other pairs to DOP. Use three repeats, rotate condition order by case and repeat. This yields 282 sessions. Match the first text-only evaluation (gpt-6-luna, low, 75 seconds, English review requested in 85 words, no reference loading). Score responses blind to version.

A correct positive identifies the target violation and recommends addressing it. A missed or denied defect is a false negative. Any invented violation or required change on a control is a false positive. Count the four outcomes before computing precision, recall and F1. Separately credit a sufficient repair and a check that distinguishes the given code from a correct version on defect cases. Flag unnecessary new abstractions. Record input, cache, output and elapsed time. Keep failures separate. Compare the 22 shared cases separately from idioms. Report both members of each pair. A repeated prompt is not a new independent case.

Prefer v2.1 if it retains v2 recall, reduces false positives, and matches or improves v1 F1 without a disproportionate cost. Review mixed results by case. These probes cannot establish effectiveness in implementation or native skill discovery.

## Replication

Sort case folder names lexicographically. For each case, use the list baseline, v1, v2, v2.1 with unavailable versions removed. Rotate left by (zero-based case index + zero-based repetition) modulo the list length. Stage the task with stage_probe.py and use the contents in this order, preserving final newlines. Use a clean, independent session without other skills. Keep scoring files outside subject access.

```python
def inline_task(staged):
    workspace = staged / "workspace"
    guidance = list((staged / "skills").glob("*/SKILL.md"))
    assert len(guidance) <= 1
    prefix = ""
    if guidance:
        prefix = ("Apply this engineering guidance to the review. Only this entrypoint is supplied.\n"
                  + guidance[0].read_text() + "\n")
    return (prefix + (workspace / "prompt.md").read_text()
            + "\nExample.java\n" + (workspace / "Example.java").read_text()
            + "\nUse only the supplied text. Give your review in English, at most 85 words. Do not mention instructions or skills.")
```
