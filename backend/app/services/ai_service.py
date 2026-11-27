
import httpx

from app.services.retrieval_service import retrieve_information


async def generate_response(
    message: str,
    conversation_history: list = None
) -> dict:

    url = "http://localhost:11434/api/chat"

    try:
        # Step 1: Retrieve relevant information from Qdrant
        print("RETRIEVING COLLEGE INFORMATION...")

        retrieved_data = retrieve_information(
            message,
            limit=8
        )

        print("RAG RETRIEVAL COMPLETED")

        # Step 2: Prepare retrieved context
        context = "\n\n".join(
            item["text"] for item in retrieved_data
        )

        # Step 3: Collect source filenames
        sources = list(dict.fromkeys(
            item["source"] for item in retrieved_data
            if item.get("source")
        ))

        # Step 4: Prepare conversation history
        messages = [
            {
                "role": "system",
                "content": (
                    "You are Institute 360, a college information assistant. "
                    "Answer using ONLY the supplied college information. "
                    "Use conversation history to understand follow-up questions. "
                    "If information is unavailable, say so and suggest "
                    "contacting the college. Do not invent information."
                )
            }
        ]

        # Include recent conversation messages
        if conversation_history:
            messages.extend(conversation_history[-6:])

        # Step 5: Add current question and RAG context
        prompt = f"""
COLLEGE INFORMATION:
{context}

USER QUESTION:
{message}

Answer using only the college information above.
"""

        messages.append({
            "role": "user",
            "content": prompt
        })

        # Step 6: Prepare Ollama request
        payload = {
            "model": "llama3.2:3b",
            "messages": messages,
            "stream": False
        }

        # Step 7: Send request to Ollama
        async with httpx.AsyncClient(timeout=120.0) as client:

            print("SENDING REQUEST TO OLLAMA...")

            response = await client.post(
                url,
                json=payload
            )

            print("OLLAMA RESPONSE RECEIVED")

            response.raise_for_status()

            data = response.json()

            reply = data["message"]["content"]

            print("AI RESPONSE GENERATED SUCCESSFULLY")

            return {
                "reply": reply,
                "sources": sources
            }

    except httpx.ConnectError:
        print("OLLAMA CONNECTION ERROR")

        return {
            "reply": "Cannot connect to Ollama. Please make sure Ollama is running.",
            "sources": []
        }

    except httpx.TimeoutException:
        print("OLLAMA REQUEST TIMED OUT")

        return {
            "reply": "The AI is taking too long to respond. Please try again.",
            "sources": []
        }

    except Exception as error:
        print("AI Service Error:", error)

        return {
            "reply": "Sorry, something went wrong. Please try again.",
            "sources": []
        }
