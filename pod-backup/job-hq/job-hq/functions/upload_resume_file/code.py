#input_type_name: UploadResumeFileInput
#output_type_name: UploadResumeFileResult
#function_name: upload_resume_file

import base64, os, tempfile, time
from pydantic import BaseModel
from lemma_sdk import FunctionContext, Pod


class UploadResumeFileInput(BaseModel):
    filename: str
    file_data: str
    mime_type: str | None = None


class UploadResumeFileResult(BaseModel):
    file_path: str
    file_url: str
    status: str


async def upload_resume_file(ctx: FunctionContext, data: UploadResumeFileInput) -> UploadResumeFileResult:
    pod = Pod.from_env()

    file_bytes = base64.b64decode(data.file_data)

    name, ext = os.path.splitext(data.filename)
    ts = int(time.time() * 1000)
    safe_name = f"{name}_{ts}{ext}"

    tmp_path = os.path.join(tempfile.gettempdir(), safe_name)
    with open(tmp_path, "wb") as f:
        f.write(file_bytes)

    pod.files.upload(tmp_path, directory_path="/me/resume")
    os.remove(tmp_path)

    dest_path = f"/me/resume/{safe_name}"
    url_info = pod.files.get_url(dest_path)

    return UploadResumeFileResult(
        file_path=dest_path,
        file_url=(url_info.app_url if hasattr(url_info, "app_url") and url_info.app_url else ""),
        status="uploaded"
    )
