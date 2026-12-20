## Using references

Apply the checks relevant to the change. Follow the links below when a trigger applies, starting with Essentials where present. Read detailed examples only to resolve a decision or uncertainty. Short references can be read in full.

In reviews, distinguish contract violations from design preferences. Give a concrete trigger, observable consequence and location for each defect. In implementation, test the affected behavior and report any unverified guarantees. Avoid unrelated rewrites.

## Review evidence

Before reporting a defect, give a counterexample reachable through the supported API under the declared types and project constraints. Label unresolved risks separately. Check guarantees already supplied by Java, the library and the implementation before adding validation or copies. Keep a sufficient solution intact. A review can legitimately have no findings.
