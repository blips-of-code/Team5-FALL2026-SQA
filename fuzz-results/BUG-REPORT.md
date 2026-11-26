\# Automated Fuzz Testing — Bug Report



\## Testing Overview



Automated fuzz testing was performed on ten selected functions from `scanner.py` and `parser.py` using `fuzz.py`. The testing methodology combined randomized input generation, targeted edge cases, and expected-output comparisons.



| Metric | Result |

|---|---:|

| Random seed | 42 |

| Functions tested | 10 |

| Total test cases | 1,084 |

| Passed | 883 |

| Failed checks | 200 |

| Exceptions | 1 |

| Total findings requiring review | 201 |

| Distinct reproduced issues | 4 |



The 201 findings represent individual test executions rather than 201 unique software defects. Four distinct issues were reproduced using simplified inputs.



\## BUG-01: Incorrect Sibling Key Depth



\- \*\*File:\*\* `parser.py`

\- \*\*Function:\*\* `getKeyRecursively()`

\- \*\*Category:\*\* Incorrect output / logic error



\*\*Input:\*\*



```python

{"a": {"child": 1}, "b": 2}

```



\*\*Expected output:\*\*



```python

\[("a", 0), ("child", 1), ("b", 0)]

```



\*\*Actual output:\*\*



```python

\[("a", 0), ("child", 1), ("b", 1)]

```



\*\*Root cause:\*\* The depth variable is incremented during recursive traversal and is not restored before processing subsequent sibling keys.



\*\*Potential impact:\*\* Incorrect depth information may affect subsequent analysis of hierarchical YAML configuration structures.



\*\*Suggested correction:\*\* Pass an incremented depth value into recursive calls without modifying the current traversal depth.



\## BUG-02: Missing Keys Associated with Lists



\- \*\*File:\*\* `parser.py`

\- \*\*Function:\*\* `getKeyRecursively()`

\- \*\*Category:\*\* Incomplete output



\*\*Input:\*\*



```python

{"items": \[1, 2, 3]}

```



\*\*Expected output:\*\*



```python

\[("items", 0)]

```



\*\*Actual output:\*\*



```python

\[]

```



\*\*Root cause:\*\* The list-processing branch records keys when processing dictionary elements but does not consistently record the parent key when the list contains scalar values or is empty.



\*\*Potential impact:\*\* Keys associated with lists may be omitted from configuration analysis.



\*\*Suggested correction:\*\* Record the parent dictionary key independently of the types of elements contained in its associated list.



\## BUG-03: Missing Nested Matching Keys



\- \*\*File:\*\* `parser.py`

\- \*\*Function:\*\* `getValsFromKey()`

\- \*\*Category:\*\* Incomplete recursive traversal



\*\*Input:\*\*



```python

{"name": {"name": "nested"}}

```



\*\*Target key:\*\* `name`



\*\*Expected output:\*\*



```python

\[{"name": "nested"}, "nested"]

```



\*\*Actual output:\*\*



```python

\[{"name": "nested"}]

```



\*\*Root cause:\*\* When a matching key is encountered, its associated value is collected, but recursive traversal does not continue through that matching value.



\*\*Potential impact:\*\* Additional occurrences of a target key may be overlooked in nested configuration structures.



\*\*Suggested correction:\*\* Continue recursive traversal after collecting a matching value if that value contains additional nested structures.



\## BUG-04: Unhandled Empty YAML List



\- \*\*File:\*\* `parser.py`

\- \*\*Function:\*\* `getSingleDict4MultiDocs()`

\- \*\*Category:\*\* Unhandled exception / boundary-case error



\*\*Input:\*\*



```python

\[\[]]

```



\*\*Expected output:\*\*



```python

{}

```



\*\*Actual output:\*\*



```text

IndexError: list index out of range

```



\*\*Root cause:\*\* The function attempts to access the first element of a list without checking whether the list is empty.



\*\*Potential impact:\*\* Processing an empty YAML sequence may cause document merging to terminate unexpectedly.



\*\*Suggested correction:\*\* Check whether a list contains elements before accessing its first element.



\## Supporting Evidence



\- `fuzz-results.csv`: Complete fuzz testing results.

\- `fuzz-findings.csv`: Failed checks and exceptions.

\- `fuzz-execution.log`: Fuzz testing execution summary.

\- `bug-reproduction.log`: Individual reproduction of the four identified issues.

\- `../screenshots/`: Screenshots of execution results and findings.



\## Limitations



Expected behavior was established using function descriptions, source-code analysis, and reference implementations. Some recursive traversal expectations may depend on the intended semantics of the original application.



The scanner validation tests primarily verify consistency with existing validation rules and do not establish comprehensive security correctness.



Passing all generated tests does not establish that a function is defect-free. Similarly, individual failed checks do not necessarily represent distinct defects.



The potential downstream impacts were inferred from the functions' roles and were not independently demonstrated through end-to-end application testing.



The original defects were preserved during this testing phase to maintain reproducible evidence.

