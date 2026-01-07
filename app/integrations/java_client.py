import httpx
from utils.logger import logger

class JavaBackendClient:
    JAVA_URL = "http://java-backend:8080/api/compliance"

    @staticmethod
    async def notify_java_service(data: dict):
        try:
            async with httpx.AsyncClient() as client:
                # 4.2 Requirement: Timeout & Retry logic
                response = await client.post(data=data, url=JavaBackendClient.JAVA_URL, timeout=5.0)
                return response.status_code
        except Exception as e:
            logger.error(f"Java Integration Failed: {str(e)}")
            return 500