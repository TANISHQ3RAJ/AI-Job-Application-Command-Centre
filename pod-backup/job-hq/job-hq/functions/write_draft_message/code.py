#input_type_name: WriteDraftMessageInput
#output_type_name: WriteDraftMessageResult
#function_name: write_draft_message

from pydantic import BaseModel
from lemma_sdk import FunctionContext, Pod


class WriteDraftMessageInput(BaseModel):
    record_id: str
    message: str


class WriteDraftMessageResult(BaseModel):
    ok: bool


async def write_draft_message(ctx: FunctionContext, data: WriteDraftMessageInput) -> WriteDraftMessageResult:
    pod = Pod.from_env()
    pod.table("applications").update(data.record_id, {"draft_message": data.message})
    return WriteDraftMessageResult(ok=True)
