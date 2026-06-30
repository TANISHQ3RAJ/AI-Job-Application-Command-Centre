#input_type_name: WriteResumeSuggestionsInput
#output_type_name: WriteResumeSuggestionsResult
#function_name: write_resume_suggestions

from pydantic import BaseModel
from lemma_sdk import FunctionContext, Pod


class WriteResumeSuggestionsInput(BaseModel):
    record_id: str
    suggestions: str


class WriteResumeSuggestionsResult(BaseModel):
    ok: bool


async def write_resume_suggestions(ctx: FunctionContext, data: WriteResumeSuggestionsInput) -> WriteResumeSuggestionsResult:
    pod = Pod.from_env()
    pod.table("applications").update(data.record_id, {"resume_suggestions": data.suggestions})
    return WriteResumeSuggestionsResult(ok=True)
