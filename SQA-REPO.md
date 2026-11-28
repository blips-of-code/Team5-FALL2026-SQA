SQA Repository Report
Project Completion
The team completed the required Software Quality Assurance activities for the project repository.
Repository Setup
* The provided project was unpacked and placed into the team repository.
* A public GitHub repository was created for the project.
* Team and project information were documented in the repository README.
4.a Fuzz Testing
Fuzz testing was integrated using fuzz.py.
The fuzzing process exercised the following 10 Python functions:
scanner.py
1. isValidUserName()
2. isValidPasswordName()
3. isValidKey()
4. checkIfValidSecret()
5. checkIfValidKeyValue()
parser.py
6. keyMiner()
7. getKeyRecursively()
8. getValuesRecursively()
9. getValsFromKey()
10. getSingleDict4MultiDocs()
The fuzz test used a deterministic random seed and executed 1,084 test cases.
The fuzzing run produced:
* 883 passed checks
* 200 failed checks
* 1 exception
* 201 findings requiring review
The fuzzing implementation and findings are available in:
* fuzz.py
* fuzz-results/fuzz-results.csv
* fuzz-results/fuzz-findings.csv
* fuzz-results/BUG-REPORT.md
* screenshots/01-fuzz-execution.png
* screenshots/02-bug-reproduction.png
* screenshots/03-fuzz-findings.png
4.b Software Forensics
Software forensic logging was integrated into the same 10 Python functions used for fuzz testing.
A centralized logging module was implemented in:
forensic_logging.py
The logging system records information useful for software forensic analysis, including:
* timestamp
* time zone
* log level
* application component
* function name
* event
* result or outcome
* input type where appropriate
Sensitive values such as usernames, passwords, secret contents, and actual key values are not written to the forensic log.
The following functions were instrumented:
scanner.py
* isValidUserName()
* isValidPasswordName()
* isValidKey()
* checkIfValidSecret()
* checkIfValidKeyValue()
parser.py
* keyMiner()
* getKeyRecursively()
* getValuesRecursively()
* getValsFromKey()
* getSingleDict4MultiDocs()
A reproducible demonstration script was added as:
forensic_demo.py
Running the script exercises all 10 instrumented functions and produces forensic records in:
forensic-results/forensic.log
Execution output is stored in:
forensic-results/forensic-execution.log
Evidence is also available in:
* screenshots/04-forensic-execution.png
* screenshots/05-forensic-log.png
The original behavior of the selected functions was preserved so that the existing fuzz-test findings remain reproducible.
4.c Continuous Integration
Continuous Integration was implemented using GitHub Actions.
The GitHub Actions workflow automatically performs the project's SQA build-and-test process when repository changes are pushed or included in a pull request.
The Software Forensics pull request was also tested through the CI workflow, and all GitHub Actions checks passed before the changes were merged into the main branch.
Verification
The Software Forensics implementation was verified using:
python forensic_demo.py
The forensic log can be inspected using:
cat forensic-results/forensic.log
The list of instrumented functions recorded in the log can be verified using:
grep -o "function=[A-Za-z0-9_]*" forensic-results/forensic.log | sort -u
Parser regression tests can be run using:
python TEST_PARSING.py
The parser suite completed all 23 tests successfully.
Fuzz testing can be reproduced using:
python fuzz.py
The legacy TEST_SCANNING.py suite contains environment-dependent tests that reference external local file paths and the external yq executable. These dependencies are part of the original project and are separate from the Software Forensics implementation.
How to Replicate the Work
1. Clone the repository.
git clone https://github.com/blips-of-code/Team5-FALL2026-SQA.git
2. Enter the project directory.
cd Team5-FALL2026-SQA
3. Create and activate a Python virtual environment.
python3 -m venv .venv
source .venv/bin/activate
4. Install the SQA dependencies.
pip install -r requirements-sqa.txt
5. Run fuzz testing.
python fuzz.py
6. Run the Software Forensics demonstration.
python forensic_demo.py
7. Inspect the generated forensic log.
cat forensic-results/forensic.log
8. Review the GitHub Actions workflow through the repository's Actions tab or by creating a pull request.
Lessons Learned
Fuzz testing demonstrated how automatically generated inputs can expose weaknesses and unexpected behavior that ordinary test cases may not reveal.
Software forensic logging showed the importance of recording useful execution context while avoiding sensitive information such as passwords, usernames, and secrets.
Continuous Integration demonstrated how automated testing can detect integration problems immediately and provide confidence that new SQA functionality does not break the existing project.

