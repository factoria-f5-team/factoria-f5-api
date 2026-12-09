from fastapi import HTTPException, UploadFile, status
import cloudinary.uploader
from cloudinary.exceptions import Error as CloudinaryError

ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif",
    "application/pdf",
}
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


def upload_file(file: UploadFile, folder: str = "factoria-f5") -> dict[str, str]:
    if not file.filename or file.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Unsupported file type. Allowed types: JPEG, PNG, WEBP, GIF, PDF.",
        )

    try:
        content = file.file.read()
    finally:
        file.file.close()

    if not content:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="The uploaded file is empty.",
        )

    if len(content) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="File size exceeds the maximum allowed size of 5 MB.",
        )

    try:
        result = cloudinary.uploader.upload(
            content,
            folder=folder,
            resource_type="auto",
        )
    except CloudinaryError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Cloudinary upload error: {exc}",
        ) from exc

    return {
        "url": result["secure_url"],
        "public_id": result["public_id"],
    }


def delete_file(public_id: str | None, resource_type: str = "image") -> None:
    if not public_id:
        return

    try:
        cloudinary.uploader.destroy(public_id, resource_type=resource_type)
    except CloudinaryError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Cloudinary delete error: {exc}",
        ) from exc