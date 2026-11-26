# Fall 2026 SQA Project

**Course:** COMP 6710: Software Quality Assurance  
**Team:** 5

## Team Members
- Sharmin Zaman
- Bhuvaneshwari Bodakuntla

## Project Overview

This repository contains our Software Quality Assurance project for Fall 2026. Using the provided KubeSec codebase, our team will implement automated fuzz testing, forensic instrumentation, and continuous integration through GitHub Actions.

## Automated Fuzz Testing

The objective of fuzz testing is to identify potential software defects by automatically executing selected functions with randomized, boundary-case, and unexpected inputs.

### Selected Functions

Ten functions were selected from `scanner.py` and `parser.py` because they perform input validation, recursive data processing, and YAML document manipulation.

| File | Function | Testing Focus |
|---|---|---|
| `scanner.py` | `isValidUserName()` | Username validation |
| `scanner.py` | `isValidPasswordName()` | Password-name validation |
| `scanner.py` | `isValidKey()` | Key-name recognition |
| `scanner.py` | `checkIfValidSecret()` | Secret-value validation |
| `scanner.py` | `checkIfValidKeyValue()` | Certificate and key recognition |
| `parser.py` | `keyMiner()` | Nested value and path discovery |
| `parser.py` | `getKeyRecursively()` | Recursive key extraction and depth tracking |
| `parser.py` | `getValuesRecursively()` | Recursive value extraction |
| `parser.py` | `getValsFromKey()` | Extraction of values associated with matching keys |
| `parser.py` | `getSingleDict4MultiDocs()` | Multi-document YAML merging |

### Testing Methodology

The automated fuzzing program will generate randomized inputs and targeted edge cases for each selected function. Testing will include strings, empty values, unexpected data types, nested dictionaries, lists, and multiple YAML document structures.

Function outputs will be evaluated against expected behavior and relevant properties. Unexpected exceptions and incorrect outputs will be recorded for further investigation.

The fuzzing program will also be integrated into GitHub Actions to support automated execution and continuous integration.

## Original Project

The original KubeSec project documentation is included below.

---


[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) 

[![forthebadge made-with-python](http://ForTheBadge.com/images/badges/made-with-python.svg)](https://www.python.org/)

[![Actions Status](https://github.com/paser-group/KubeSec/workflows/Build%20KubeTaint/badge.svg)](https://github.com/Build%20TaintPupp/actions)


# Taintube: Taint Tracking for Security Analysis of Kubernetes Manifests 

## Development Environment
We use Conda to manage the virtual environment for KubeSec. To see the content of the environment, see [environment.yml](./environment.yml).

To use the environment, use the following commands.

```bash
# Create
conda env create -f environment.yml

# Activate
conda activate KUBESEC

# Deactivate
conda deactivate

# Export (if you modify the environment)
conda env export --from-history > environment.yml
```

## Running the tool

The tool is available as a Docker image: https://hub.docker.com/repository/docker/akondrahman/sli-kube 

### Instruction to run the tool from Docker Hub:

- docker rm $(docker ps -a -f status=exited -f status=created -q)
- docker rmi -f $(docker images -a -q)
- docker pull akondrahman/sli-kube
- docker images -a
- docker run --rm -it akondrahman/sli-kube bash
- cd SLI-KUBE-WORK/KubeSec-master/
- python3 main.py

### Build and run locally
You can also build the docker container locally.

After running the tool, you will find a CSV file called 'slikube_results.csv' in the scanned directory.

```bash
# Build the image
docker build -t slikube .

# Run the container 
# Replace '/Users/phu/Desktop/tf-open-source/aws-eks-base' with your local path
docker run --rm -v /Users/phu/Desktop/tf-open-source/aws-eks-base:/iac --name slikube slikube /iac
```

## Collaborators 

Akond Rahman (Lead), Rahul Pandita, and Shazibul Islam Shamim 


