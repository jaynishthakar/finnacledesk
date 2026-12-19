"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from collections.abc import Sequence
from pathlib import Path
from typing import Annotated, Any

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from mcp.types import ContentBlock
from pydantic import BaseModel, ConfigDict, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

CLAIMS_PATH = Path(__file__).resolve().parents[1] / "data" / "expense_claims.csv"


class ClaimsToolInput(BaseModel):
    """The claims tool accepts an empty argument object."""

    model_config = ConfigDict(extra="forbid")


class FinnacleMCP(FastMCP):
    async def call_tool(self, name: str, arguments: dict[str, Any]) -> Sequence[ContentBlock] | dict[str, Any]:
        if name == "get_my_expense_claims":
            # Validate before FastMCP builds the arguments for the tool function.
            ClaimsToolInput.model_validate(arguments)
        return await super().call_tool(name, arguments)


mcp = FinnacleMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """Return the current employee's expense claims as a JSON list, newest expense first.

    This tool takes no inputs. The desk supplies the employee ID in request metadata.
    A successful lookup with no matching claims returns an empty list.

    Each claim has a claim_id and employee_id, an expense_date (YYYY-MM-DD),
    the vendor name and expense category, the amount as a whole number of
    rupees, the claim status, decided_by (a decision code or an empty string
    if the claim has no decision), and submitted_on (YYYY-MM-DD).
    """
    asker_id = asker_id_from(ctx)
    if not asker_id:
        raise ValueError("No asker_id in request metadata")

    with CLAIMS_PATH.open(encoding="utf-8", newline="") as claims_file:
        claims = [
            row | {"amount": int(row["amount"])}
            for row in csv.DictReader(claims_file)
            if row["employee_id"] == asker_id
        ]
    claims.sort(key=lambda claim: claim["expense_date"], reverse=True)
    logger.info("get_my_expense_claims returned %d claims", len(claims))
    return json.dumps(claims, ensure_ascii=False)
