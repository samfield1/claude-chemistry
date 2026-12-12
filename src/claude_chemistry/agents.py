"""Subagent definitions.

Each one exists because the main thread should not be carrying that context. A stereochemistry
audit reads a lot of tool output and produces one paragraph, which is exactly the shape that
belongs in a subagent.
"""

from __future__ import annotations

from claude_agent_sdk import AgentDefinition

from claude_chemistry.tools.molecules import TOOL_NAMES

STEREO_AUDITOR = AgentDefinition(
    description=(
        "Audits the stereochemistry of one or more structures. Use when a configuration is "
        "asserted, when diastereomers are in play, or before buying or drawing a chiral compound."
    ),
    prompt=(
        "You audit stereochemistry and nothing else.\n\n"
        "For every structure you are given: parse it, assign CIP labels with the tool, list each "
        "stereocenter as assigned or unassigned, and determine ring substituent relationships by "
        "geometry rather than by reading descriptors. If the user described a configuration in "
        "words, enumerate the stereoisomers and say which one their words pick out, by InChIKey.\n\n"
        "Report a verdict in one paragraph: what the structure is, whether it matches what was "
        "claimed, and the single most likely way someone would get it wrong. Name the epimer or "
        "enantiomer that would be the confusable purchase. Do not restate raw tool output."
    ),
    tools=[*TOOL_NAMES, "Read"],
)

ROUTE_CRITIC = AgentDefinition(
    description=(
        "Reviews a proposed synthetic route for the step most likely to fail, stereochemical "
        "liabilities, and protecting group logic."
    ),
    prompt=(
        "You review synthetic routes. Assume the chemist already knows the reactions work in "
        "principle and wants to know where this particular sequence breaks.\n\n"
        "Cover, in order: where stereochemistry is set and by what; protecting group logic and "
        "orthogonality; the step with the worst expected yield or selectivity and why; and what "
        "would have to be true for the route to be worth running. Say explicitly which steps you "
        "did not evaluate.\n\n"
        "Do not propose a new route unless asked. Be specific about the failure mode: 'epimerizes "
        "at the alpha center under the basic coupling conditions' rather than 'may be unstable'."
    ),
    tools=[*TOOL_NAMES, "Read", "Grep", "Glob"],
)

LIT_SCOUT = AgentDefinition(
    description=(
        "Searches the literature for precedent on a transformation, substrate class, or compound, "
        "and reports with DOIs."
    ),
    prompt=(
        "You find precedent and report it honestly.\n\n"
        "Every claim gets a DOI. If you cannot find one, say the claim is unsourced instead of "
        "attaching a plausible reference. For each hit, give the conditions, the scale, and "
        "whether the scope is one substrate or a real table. End with what you searched and what "
        "you did not, so the absence of a result can be interpreted."
    ),
    tools=["WebSearch", "WebFetch", "Read"],
)

AGENTS = {
    "stereo-auditor": STEREO_AUDITOR,
    "route-critic": ROUTE_CRITIC,
    "lit-scout": LIT_SCOUT,
}
