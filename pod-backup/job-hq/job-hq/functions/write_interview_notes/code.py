#input_type_name: WriteInterviewNotesInput
#output_type_name: WriteInterviewNotesResult
#function_name: write_interview_notes

from pydantic import BaseModel
from lemma_sdk import FunctionContext, Pod


class WriteInterviewNotesInput(BaseModel):
    record_id: str
    notes: str


class WriteInterviewNotesResult(BaseModel):
    ok: bool


async def write_interview_notes(ctx: FunctionContext, data: WriteInterviewNotesInput) -> WriteInterviewNotesResult:
    pod = Pod.from_env()
    pod.table("applications").update(data.record_id, {"interview_notes": data.notes})
    return WriteInterviewNotesResult(ok=True)
