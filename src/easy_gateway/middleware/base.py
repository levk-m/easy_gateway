from fastapi import Request, Response

# from fastapi import Response as FastAPIResponse


class Middleware:
    async def before_request(self, req: Request) -> Request | Response:
        return req

    async def after_response(self, req: Request, res: Response) -> Response:
        return res
