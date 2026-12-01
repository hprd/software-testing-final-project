#!/usr/bin/env python3
"""Tool locations for this project, resolved relative to the repository.

Everything inside the repository is found relative to its root. External tools
(JDK, Maven, the offline Maven repository, pinned stock NonDex JARs) live in one
tools folder, by default ``testing-tools/`` next to the repository checkout:

    <parent>/software-testing-final-project/   (this repository)
    <parent>/testing-tools/                     (PROJECT_TOOLS)
        source-context-comparison/jdk-11.0.33+10/
        apache-maven-3.9.9/bin/mvn
        maven-repository/
        nondex-stock-f1f407c/
        temurin-jdk21/                           (only for the Java 21 Hashtable fixture)

Override the whole folder with PROJECT_TOOLS, or one tool with its own variable.
Run this file to print the resolved paths and whether they exist.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path(os.environ.get('PROJECT_TOOLS', ROOT.parent / 'testing-tools')).resolve()


def _tool(variable, relative):
    return Path(os.environ[variable]).resolve() if os.environ.get(variable) else TOOLS / relative


JAVA_HOME = _tool('PROJECT_JAVA_HOME', 'source-context-comparison/jdk-11.0.33+10')
JAVA21_HOME = _tool('PROJECT_JAVA21_HOME', 'temurin-jdk21')
MAVEN = _tool('PROJECT_MAVEN', 'apache-maven-3.9.9/bin/mvn')
MAVEN_REPO = _tool('PROJECT_MAVEN_REPO', 'maven-repository')
STOCK_NONDEX_JARS = _tool('PROJECT_STOCK_NONDEX_JARS', 'nondex-stock-f1f407c')
ASM_DIR = MAVEN_REPO / 'org/ow2/asm'
ASM_JAR = ASM_DIR / 'asm/9.9/asm-9.9.jar'

PATHS = {'ROOT': ROOT, 'PROJECT_TOOLS': TOOLS, 'PROJECT_JAVA_HOME': JAVA_HOME, 'PROJECT_JAVA21_HOME': JAVA21_HOME,
         'PROJECT_MAVEN': MAVEN, 'PROJECT_MAVEN_REPO': MAVEN_REPO, 'PROJECT_STOCK_NONDEX_JARS': STOCK_NONDEX_JARS,
         'ASM_JAR': ASM_JAR}

if __name__ == '__main__':
    for name, path in PATHS.items():
        print(f'{name:26} {"ok " if path.exists() else "MISSING"} {path}')
