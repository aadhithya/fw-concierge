"""The UI forgets a research on a 404, so the API must answer 404 only when there is no such job."""

import pytest
from fastapi import HTTPException

from concierge import deps
from concierge.api import job_row


async def test_an_unknown_job_is_a_404(stack):
    with pytest.raises(HTTPException) as refused:
        await job_row("no-such-job")
    assert refused.value.status_code == 404


async def test_a_database_failure_is_not_a_404(stack, monkeypatch):
    async def down(job_id):
        raise ConnectionError("the database is down")

    monkeypatch.setattr(deps.client, "status", down)
    with pytest.raises(ConnectionError):
        await job_row("any-job")
