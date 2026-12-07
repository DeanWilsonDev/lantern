#!/usr/bin/env python3
"""Moves Lexifera test programs into a scenario suite (docs/scenario-tests.md).

Usage: convert-to-scenarios.py SUITE PROGRAM...

Each program's main.nox becomes engine/tests/lexifera-scenarios/SUITE/programs/PROGRAM.nox, its code wrapped in the
namespace lantern:::scenarios:::PROGRAM_WITH_UNDERSCORES, and its main becomes that namespace's Run. The first game start
in main (`NAME := lantern:::testing:::StartLexifera...(manifest, ...); defer delete NAME;`) starts the prepared host
instead (the matching Begin helper); any later start stays a full start. The suite's main.nox, nox.json and
expected.txt are written again from every program file in the suite, and the old program folders are removed with git.
A program that doesn't fit is left where it is and listed with the reason.
"""
import json
import os
import re
import subprocess
import sys

ENGINE_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROGRAMS_DIRECTORY = os.path.join(ENGINE_DIRECTORY, "tests", "lexifera")
SUITES_DIRECTORY = os.path.join(ENGINE_DIRECTORY, "tests", "lexifera-scenarios")
FIRST_START = re.compile(
    r"^    (\w+) := lantern:::testing:::((?:StartLexifera|LoadLexiferaSlot)\w*)\(manifest((?:, [^;\n]*)?)\);\n"
    r"    defer delete \1;\n",
    re.M,
)
ANY_START = re.compile(r"lantern:::testing:::(?:StartLexifera|LoadLexiferaSlot)\w*\(|new lantern:::host:::GameHost\(")
BLOCK_START = re.compile(
    r"^(        +)(\w+) := lantern:::testing:::((?:StartLexifera|LoadLexiferaSlot)\w*)\(manifest((?:, [^;\n]*)?)\);\n"
    r"\1defer delete \2;\n",
    re.M,
)
IMPORT_LINE = re.compile(r"^(\w+) :: import [\w:]+;\n", re.M)
NOT_CONVERTED_STARTS = {"StartLexiferaWithMenu"}


def BeginNameFor(startName):
    if startName.startswith("Start"):
        return "Begin" + startName[len("Start"):]
    return startName.replace("LoadLexiferaSlot", "BeginLexiferaFromSlot")


def NamespaceFor(programName):
    return programName.replace("-", "_")


def MainBody(source):
    match = re.search(r"^main :: \(\) -> i32 \{\n(.*?)^\}\n", source, re.S | re.M)
    return match


def StartingCalls(source):
    """A pattern for every call that starts a game: a rig start, or a call to one of the program's own functions
    that makes one."""
    names = []
    for functionMatch in re.finditer(r"^(\w+) :: \([^\n]*\{\n(.*?)^\}\n", source, re.S | re.M):
        if functionMatch.group(1) != "main" and ANY_START.search(functionMatch.group(2)):
            names.append(functionMatch.group(1))
    alternatives = [ANY_START.pattern] + [r"\b" + name + r"\(" for name in names]
    return re.compile("|".join(alternatives))


def ConvertProgram(programName):
    sourcePath = os.path.join(PROGRAMS_DIRECTORY, programName, "main.nox")
    source = open(sourcePath).read()
    startingCall = StartingCalls(source)
    mainMatch = MainBody(source)
    if not mainMatch:
        return None, "no main"
    body = mainMatch.group(1)
    opening = "    manifest := lantern:::testing:::LoadLexiferaManifest();\n    defer delete manifest;\n"
    if not body.startswith(opening):
        return None, "main doesn't load the manifest first"
    body = body[len(opening):]
    startMatch = FIRST_START.search(body)
    helperSource = ""
    if re.search(r"^    return (?!0;)", body, re.M):
        return None, "main returns something other than 0"
    blockMatch = BLOCK_START.search(body)
    if not startMatch and blockMatch and startingCall.search(body[: blockMatch.start()]):
        return None, "main starts a game before the first start it could give the prepared one"
    if not startMatch and blockMatch:
        if blockMatch.group(3) in NOT_CONVERTED_STARTS:
            return None, "starts with the title menu"
        indent, blockHostName = blockMatch.group(1), blockMatch.group(2)
        if re.search(r"\b" + blockHostName + r" = ", body):
            return None, "main assigns its host again"
        beginCall = (
            f"{indent}{blockHostName} := preparedHost;\n"
            f"{indent}lantern:::testing:::{BeginNameFor(blockMatch.group(3))}({blockHostName}{blockMatch.group(4)});\n"
            f"{indent}defer {blockHostName}->EndSession();\n"
        )
        body = body[: blockMatch.start()] + beginCall + body[blockMatch.end():]
        rest = (IMPORT_LINE.sub("", source[: mainMatch.start()]) + source[mainMatch.end():]).strip("\n")
        return Wrapped(programName, source, rest, "preparedHost", body), ""
    if not startMatch:
        body, helperSource, reason = UseThePreparedHostInAHelper(source, body, startingCall)
        if reason:
            return None, reason
        hostName = "preparedHost"
        rest = IMPORT_LINE.sub("", source[: mainMatch.start()]) + source[mainMatch.end():]
        rest = (rest.strip("\n") + "\n\n" + helperSource).strip("\n")
        return Wrapped(programName, source, rest, hostName, body), ""
    hostName = startMatch.group(1)
    if startingCall.search(body[: startMatch.start()]) or len(startingCall.findall(source)) != 1:
        return None, "main starts the prepared game and also starts another, which can't share the process with it"
    if re.search(r"\b" + hostName + r" = ", body):
        return None, "main assigns its host again"
    if re.search(r"^    return (?!0;)", body, re.M):
        return None, "main returns something other than 0"
    arguments = startMatch.group(3)
    beginCall = f"    lantern:::testing:::{BeginNameFor(startMatch.group(2))}({hostName}{arguments});\n"
    body = body[: startMatch.start()] + beginCall + body[startMatch.end():]
    body = re.sub(r"^(\s*)return 0;\n", r"\1return;\n", body, flags=re.M)
    rest = IMPORT_LINE.sub("", source[: mainMatch.start()]) + source[mainMatch.end():]
    rest = rest.strip("\n")
    return Wrapped(programName, source, rest, hostName, body), ""


def UseThePreparedHostInAHelper(source, body, startingCall):
    """Main has no start of its own: the first helper main calls with the manifest, whose body begins with a start,
    gets a copy that starts the prepared host instead, and main's first call goes to the copy."""
    for callMatch in re.finditer(r"^    (\w+)\(manifest((?:, [^;\n]*)?)\);\n", body, re.M):
        if startingCall.search(body[: callMatch.start()]):
            return body, "", "main starts a game before the helper that would use the prepared one"
        helperName = callMatch.group(1)
        helperMatch = re.search(
            r"^" + helperName + r" :: \(manifest: lantern:::host:::GameManifest\*([^)]*)\) -> void \{\n(.*?)^\}\n", source, re.S | re.M
        )
        if not helperMatch:
            return body, "", f"main calls {helperName} first, which isn't a manifest-only helper"
        helperParameters = helperMatch.group(1)
        helperBody = helperMatch.group(2)
        startMatch = FIRST_START.search(helperBody)
        if not startMatch:
            return body, "", f"{helperName} doesn't begin with a start"
        if startMatch.group(2) in NOT_CONVERTED_STARTS:
            return body, "", "starts with the title menu"
        hostName = startMatch.group(1)
        if re.search(r"\b" + hostName + r" = ", helperBody):
            return body, "", f"{helperName} assigns its host again"
        beginCall = (
            f"    lantern:::testing:::{BeginNameFor(startMatch.group(2))}({hostName}{startMatch.group(3)});\n"
            f"    defer {hostName}->EndSession();\n"
        )
        copiedBody = helperBody[: startMatch.start()] + beginCall + helperBody[startMatch.end():]
        copiedName = helperName + "OnPreparedHost"
        helperSource = (
            f"{copiedName} :: (manifest: lantern:::host:::GameManifest*{helperParameters}, {hostName}: lantern:::host:::GameHost~*) -> void {{\n"
            f"{copiedBody}}}\n"
        )
        body = body[: callMatch.start()] + f"    {copiedName}(manifest{callMatch.group(2)}, preparedHost);\n" + body[callMatch.end():]
        return body, helperSource, ""
    return body, "", "main neither starts the game nor calls a helper with the manifest"


def Wrapped(programName, source, rest, hostName, body):
    body = re.sub(r"^(\s*)return 0;\n", r"\1return;\n", body, flags=re.M)
    imports = "".join(m.group(0) for m in IMPORT_LINE.finditer(source))
    runFunction = (
        f"Run :: (runner: lantern:::testing:::ScenarioRunner~*, manifest: lantern:::host:::GameManifest*, "
        f"{hostName}: lantern:::host:::GameHost~*) -> void {{\n{body}}}\n"
    )
    inner = (rest + "\n\n" if rest else "") + runFunction
    indented = "".join(("    " + line if line.strip() else line) for line in inner.splitlines(keepends=True))
    converted = f"{imports}\nlantern:::scenarios:::{NamespaceFor(programName)} :: namespace {{\n{indented}}}\n"
    return converted


def WriteSuite(suiteName, extraSources):
    suiteDirectory = os.path.join(SUITES_DIRECTORY, suiteName)
    programsDirectory = os.path.join(suiteDirectory, "programs")
    programNames = sorted(name[: -len(".nox")] for name in os.listdir(programsDirectory) if name.endswith(".nox"))
    suiteProject = os.path.join(suiteDirectory, "nox.json")
    template = json.load(open(suiteProject if os.path.exists(suiteProject) else os.path.join(SUITES_DIRECTORY, "talks", "nox.json")))
    sources = [source for source in template["sources"] if source != "main.nox" and not source.startswith("programs/")]
    for source in extraSources:
        if source not in sources:
            sources.append(source)
    sources += [f"programs/{name}.nox" for name in programNames] + ["main.nox"]
    template["name"] = f"lexifera-scenarios-{suiteName}"
    template["sources"] = sources
    open(os.path.join(suiteDirectory, "nox.json"), "w").write(json.dumps(template, indent=2) + "\n")
    dispatch = "".join(
        f'    {"if" if index == 0 else "} else if"} name == "{name}" {{\n'
        f"        lantern:::scenarios:::{NamespaceFor(name)}:::Run(runner, manifest, host);\n"
        for index, name in enumerate(programNames)
    )
    names = ",\n".join(f'        "{name}"' for name in programNames)
    main = f"""// Lexifera's {suiteName} scenarios: one prepared game, a forked child per scenario (docs/scenario-tests.md). Each
// scenario is the program of the same name, moved into programs/ by engine/tools/convert-to-scenarios.py.
NyxC :: import NyxC;
ChaosUiC :: import ChaosUiC;
lantern :: import lantern;

RunScenario :: (name: string, runner: lantern:::testing:::ScenarioRunner~*, manifest: lantern:::host:::GameManifest*, host: lantern:::host:::GameHost~*) -> void {{
{dispatch}    }} else {{
        assert(false, "the scenario is known");
    }}
}}

main :: () -> i32 {{
    manifest := lantern:::testing:::LoadLexiferaManifest();
    defer delete manifest;
    host := lantern:::testing:::PrepareLexiferaForScenarios(manifest);
    defer delete host;
    names: Array<string>! = [
{names}
    ];
    defer delete names;
    runner := new lantern:::testing:::ScenarioRunner("{suiteName}", "tests/lexifera-scenarios/{suiteName}", names);
    defer delete runner;
    while runner->NextChild() {{
        scenarioName: string! = `${{runner->ChildName()}}`;
        RunScenario(scenarioName, runner, manifest, host);
        delete scenarioName;
        runner->EndChild();
    }}
    failures: i32 = runner->Report();
    assert(failures == 0, "every {suiteName} scenario passes");
    return 0;
}}
"""
    open(os.path.join(suiteDirectory, "main.nox"), "w").write(main)
    expected = "exit: 0\nstdout:\n" + "".join(f"scenario passed: {name}\n" for name in programNames)
    open(os.path.join(suiteDirectory, "expected.txt"), "w").write(expected)


def Main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    suiteName = sys.argv[1]
    programsDirectory = os.path.join(SUITES_DIRECTORY, suiteName, "programs")
    os.makedirs(programsDirectory, exist_ok=True)
    extraSources = []
    for programName in sys.argv[2:]:
        programName = programName.rstrip("/")
        converted, reason = ConvertProgram(programName)
        if converted is None:
            print(f"left {programName}: {reason}")
            continue
        open(os.path.join(programsDirectory, programName + ".nox"), "w").write(converted)
        programProject = json.load(open(os.path.join(PROGRAMS_DIRECTORY, programName, "nox.json")))
        extraSources += [source for source in programProject["sources"] if source != "main.nox"]
        subprocess.run(["git", "rm", "-rqf", os.path.join(PROGRAMS_DIRECTORY, programName)], check=True)
        print(f"moved {programName}")
    WriteSuite(suiteName, extraSources)
    return 0


if __name__ == "__main__":
    sys.exit(Main())
