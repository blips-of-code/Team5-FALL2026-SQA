import parser
import scanner


def run_forensic_demo():
    print("Running Software Forensics Demo")
    print("=" * 40)

    print("1. scanner.isValidUserName")
    print(scanner.isValidUserName("example"))

    print("2. scanner.isValidPasswordName")
    print(scanner.isValidPasswordName("example"))

    print("3. scanner.isValidKey")
    print(scanner.isValidKey("key"))

    print("4. scanner.checkIfValidSecret")
    print(scanner.checkIfValidSecret("examplevalue"))

    print("5. scanner.checkIfValidKeyValue")
    print(scanner.checkIfValidKeyValue("ssh-rsa-example"))

    sample_dict = {
        "a": {
            "b": "value"
        },
        "c": [
            {
                "d": "x"
            }
        ]
    }

    print("6. parser.keyMiner")
    print(parser.keyMiner(sample_dict, "value"))

    print("7. parser.getKeyRecursively")
    keys = []
    parser.getKeyRecursively(sample_dict, keys)
    print(keys)

    print("8. parser.getValuesRecursively")
    print(list(parser.getValuesRecursively(sample_dict)))

    print("9. parser.getValsFromKey")
    values = []
    parser.getValsFromKey(sample_dict, "b", values)
    print(values)

    print("10. parser.getSingleDict4MultiDocs")
    print(
        parser.getSingleDict4MultiDocs(
            [
                {"a": 1},
                {"b": 2}
            ]
        )
    )

    print("=" * 40)
    print("Forensic demo completed.")
    print("See forensic-results/forensic.log for forensic records.")


if __name__ == "__main__":
    run_forensic_demo()
