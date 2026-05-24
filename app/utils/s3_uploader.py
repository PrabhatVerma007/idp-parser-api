import boto3
import os

from dotenv import load_dotenv

from app.utils.logger import logger

load_dotenv()


s3 = boto3.client(
    "s3",
    aws_access_key_id=os.getenv(
        "AWS_ACCESS_KEY_ID"
    ),

    aws_secret_access_key=os.getenv(
        "AWS_SECRET_ACCESS_KEY"
    ),

    region_name=os.getenv(
        "AWS_REGION"
    )
)

BUCKET = os.getenv(
    "S3_BUCKET_NAME"
)


def upload_file_bytes(
    file_bytes,
    s3_key,
    content_type
):

    try:

        s3.put_object(
            Bucket=BUCKET,
            Key=s3_key,
            Body=file_bytes,
            ContentType=content_type
        )

        logger.info(
            f"S3 Upload Success: {s3_key}"
        )

    except Exception as e:

        logger.error(
            f"S3 Upload Failed: {str(e)}"
        )

        raise e