# AWS Agentic SRE (Site Reliability Engineer)

## Project Overview
This project builds an automated Cloud Operations Agent using **Amazon Bedrock** and **AWS Lambda**. The agent acts as a Tier-1 SRE, capable of diagnosing server errors using a Knowledge Base and autonomously executing remediation scripts.

## Architecture
- **Brain:** Amazon Bedrock Agent (Model: Claude 3 Sonnet)
- **Knowledge Base:** S3 bucket with vectorized technical runbooks (Titan Embeddings).
- **Action Group:** AWS Lambda (Python 3.12) simulating infrastructure commands.
- **Security:** Implemented Resource-based policies for secure Bedrock-to-Lambda invocation.

## Capabilities
1. **Diagnostic RAG:** Queries `server_runbook.txt` to identify protocols for specific HTTP error codes.
2. **Autonomous Remediation:** The Agent triggers `lambda_function.py` to restart servers when the protocol dictates (e.g., Error 500).<img width="2816" height="1536" alt="Gemini_Generated_Image_y23cc8y23cc8y23c" src="https://github.com/user-attachments/assets/7830db47-bbf0-44a3-8ee5-52b78b7c298e" />
