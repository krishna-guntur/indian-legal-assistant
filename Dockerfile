FROM public.ecr.aws/lambda/python:3.12

COPY requirements-lambda.txt ${LAMBDA_TASK_ROOT}/requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

COPY src/legal_assistant ${LAMBDA_TASK_ROOT}/legal_assistant

CMD ["legal_assistant.handler.lambda_handler"]