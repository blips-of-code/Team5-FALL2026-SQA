
"""
Automated fuzz testing for the SQA semester project.

Tests ten selected functions from scanner.py and parser.py
using randomized inputs and targeted edge cases.
"""

import csv
import random
import string
from collections import Counter
from copy import deepcopy
from pathlib import Path

import scanner
import parser
import constants


SEED = 42
NUM_TESTS = 100
rng = random.Random(SEED)

RESULTS_DIR = Path("fuzz-results")
RESULTS_DIR.mkdir(exist_ok=True)

results = []


# Input generation

def random_string():
    length = rng.randint(0, 80)
    alphabet = string.ascii_letters + string.digits + string.punctuation + " "
    return "".join(rng.choices(alphabet, k=length))


def random_scalar():
    return rng.choice([
        random_string(),
        rng.randint(-10000, 10000),
        rng.random(),
        True,
        False,
        None
    ])


def random_nested(depth=0):
    if depth >= 3:
        return random_scalar()

    kind = rng.choice(["dict", "list", "scalar"])

    if kind == "dict":
        return {
            rng.choice(["name", "key", "value", "user", "data"]) + str(i):
            random_nested(depth + 1)
            for i in range(rng.randint(0, 4))
        }

    if kind == "list":
        return [
            random_nested(depth + 1)
            for _ in range(rng.randint(0, 4))
        ]

    return random_scalar()


# Test execution and result recording

def run_case(function, args, expected, invoke=None, category="random"):
    try:
        copied_args = deepcopy(args)

        if invoke is None:
            actual = function(*copied_args)
        else:
            actual = invoke(function, *copied_args)

        status = "PASS" if actual == expected else "FAIL"
        error = ""

    except Exception as exc:
        actual = None
        status = "EXCEPTION"
        error = f"{type(exc).__name__}: {exc}"

    results.append({
        "Function": function.__name__,
        "Category": category,
        "Input": repr(args),
        "Expected": repr(expected),
        "Actual": repr(actual),
        "Status": status,
        "Error": error
    })


# Scanner validation functions

def fuzz_validator(function, keywords, reject_matches):
    # Known matching and nonmatching inputs
    for keyword in keywords:
        run_case(
            function,
            (keyword,),
            not reject_matches,
            category="keyword"
        )

    for value in [None, 0, True, [], {}, 3.14]:
        run_case(function, (value,), False, category="edge")

    # Randomized strings, including injected keywords
    for _ in range(NUM_TESTS):
        value = random_string()

        if rng.choice([True, False]):
            value += rng.choice(keywords)

        contains_keyword = any(k in value for k in keywords)
        expected = not contains_keyword if reject_matches else contains_keyword

        run_case(function, (value,), expected)


def fuzz_secret():
    function = scanner.checkIfValidSecret

    for value in ["", " ", "a", "ab", None, 0, [], {}]:
        run_case(function, (value,), False, category="edge")

    for value in constants.INVALID_SECRET_CONFIG_VALUES:
        run_case(function, (value.upper(),), False, category="keyword")

    for _ in range(NUM_TESTS):
        value = random_string()

        if rng.choice([True, False]):
            value += rng.choice(constants.INVALID_SECRET_CONFIG_VALUES)

        normalized = value.strip().lower()

        expected = (
            len(normalized) > 2
            and not any(
                k in normalized
                for k in constants.INVALID_SECRET_CONFIG_VALUES
            )
        )

        run_case(function, (value,), expected)


# Parser reference behavior

def expected_keys(data, depth=0):
    output = []

    if isinstance(data, dict):
        for key, value in sorted(data.items(), key=lambda item: str(item[0])):
            output.append((key, depth))
            output.extend(expected_keys(value, depth + 1))

    elif isinstance(data, list):
        for item in data:
            output.extend(expected_keys(item, depth))

    return output


def expected_values(data):
    if isinstance(data, dict):
        return [
            leaf
            for value in data.values()
            for leaf in expected_values(value)
        ]

    if isinstance(data, list):
        return [
            leaf
            for value in data
            for leaf in expected_values(value)
        ]

    return [data]


def expected_matching_values(data, target):
    output = []

    if isinstance(data, dict):
        for key, value in data.items():
            if key == target:
                output.append(value)

            output.extend(expected_matching_values(value, target))

    elif isinstance(data, list):
        for item in data:
            output.extend(expected_matching_values(item, target))

    return output


# Adapters for functions that mutate lists or return generators

def collect_keys(function, data):
    output = []
    function(data, output)
    return output


def collect_values(function, data):
    return list(function(data))


def collect_matching_values(function, data, target):
    output = []
    function(data, target, output)
    return output


# Parser fuzz tests

def fuzz_key_miner():
    function = parser.keyMiner

    for _ in range(NUM_TESTS):
        marker = "target_" + random_string()

        data = {
            "outer": [
                {"other": random_nested()},
                {"inner": marker}
            ]
        }

        run_case(
            function,
            (data, marker),
            ["outer", "1", "inner", marker]
        )

    run_case(function, ({}, "missing"), None, category="edge")
    run_case(function, ([], "missing"), None, category="edge")


def fuzz_recursive_keys():
    function = parser.getKeyRecursively

    edge_cases = [
        {"a": {"child": 1}, "b": 2},
        {"items": [1, 2, 3]},
        {"items": []},
        {"items": [{"a": 1}, {"b": 2}]},
        {}
    ]

    for data in edge_cases:
        run_case(
            function,
            (data,),
            expected_keys(data),
            invoke=collect_keys,
            category="edge"
        )

    for _ in range(NUM_TESTS):
        data = {
            "a": random_nested(),
            "b": random_nested()
        }

        run_case(
            function,
            (data,),
            expected_keys(data),
            invoke=collect_keys
        )


def fuzz_recursive_values():
    function = parser.getValuesRecursively

    for data in [{}, [], None, {"a": [1, {"b": 2}]}]:
        run_case(
            function,
            (data,),
            expected_values(data),
            invoke=collect_values,
            category="edge"
        )

    for _ in range(NUM_TESTS):
        data = random_nested()

        run_case(
            function,
            (data,),
            expected_values(data),
            invoke=collect_values
        )


def fuzz_matching_values():
    function = parser.getValsFromKey

    edge_cases = [
        {"name": {"name": "nested"}},
        {"outer": {"name": "example"}},
        {"items": [{"name": "a"}, {"name": "b"}]},
        {"items": [[{"name": "nested-list"}]]},
        {}
    ]

    for data in edge_cases:
        run_case(
            function,
            (data, "name"),
            expected_matching_values(data, "name"),
            invoke=collect_matching_values,
            category="edge"
        )

    for _ in range(NUM_TESTS):
        data = {
            "name": {"name": random_scalar()},
            "items": [{"name": random_scalar()}],
            "other": random_nested()
        }

        run_case(
            function,
            (data, "name"),
            expected_matching_values(data, "name"),
            invoke=collect_matching_values
        )


def fuzz_multiple_documents():
    function = parser.getSingleDict4MultiDocs

    edge_cases = [
        ([], {}),
        ([None], {}),
        ([{}], {}),
        ([[]], {}),
        ([{"a": 1}, {"b": 2}], {"a": 1, "b": 2}),
        ([[{"a": 1}]], {"a": 1})
    ]

    for data, expected in edge_cases:
        run_case(function, (data,), expected, category="edge")

    for _ in range(NUM_TESTS):
        documents = [
            {"first": random_scalar()},
            {"second": random_nested()},
            {"third": random_scalar()}
        ]

        expected = {
            key: value
            for document in documents
            for key, value in document.items()
        }

        run_case(function, (documents,), expected)


# Save results and print execution summary

def save_results():
    fields = [
        "Function",
        "Category",
        "Input",
        "Expected",
        "Actual",
        "Status",
        "Error"
    ]

    findings = [
        row for row in results
        if row["Status"] != "PASS"
    ]

    for filename, rows in [
        ("fuzz-results.csv", results),
        ("fuzz-findings.csv", findings)
    ]:
        with (RESULTS_DIR / filename).open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    print("\nSQA FUZZ TESTING SUMMARY")
    print("=" * 75)
    print(f"Random seed: {SEED}")
    print(f"Total test cases: {len(results)}")
    print(f"Functions tested: {len(set(r['Function'] for r in results))}")
    print()

    for name in dict.fromkeys(r["Function"] for r in results):
        counts = Counter(
            r["Status"] for r in results
            if r["Function"] == name
        )

        print(
            f"{name:30} "
            f"PASS: {counts['PASS']:3}  "
            f"FAIL: {counts['FAIL']:3}  "
            f"EXCEPTION: {counts['EXCEPTION']:3}"
        )

    print("=" * 75)

    totals = Counter(r["Status"] for r in results)

    print(f"Passed: {totals['PASS']}")
    print(f"Failed checks: {totals['FAIL']}")
    print(f"Exceptions: {totals['EXCEPTION']}")
    print(f"Total findings requiring review: {len(findings)}")
    print(f"Results saved to: {RESULTS_DIR}")


def main():
    fuzz_validator(
        scanner.isValidUserName,
        constants.FORBIDDEN_USER_NAMES,
        True
    )

    fuzz_validator(
        scanner.isValidPasswordName,
        constants.FORBIDDEN_PASS_NAMES,
        True
    )

    fuzz_validator(
        scanner.isValidKey,
        constants.LEGIT_KEY_NAMES,
        False
    )

    fuzz_secret()

    fuzz_validator(
        scanner.checkIfValidKeyValue,
        constants.VALID_KEY_STRING,
        False
    )

    fuzz_key_miner()
    fuzz_recursive_keys()
    fuzz_recursive_values()
    fuzz_matching_values()
    fuzz_multiple_documents()

    save_results()


if __name__ == "__main__":
    main()
