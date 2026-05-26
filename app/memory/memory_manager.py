import redis
import json


redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


def save_conversation(user_id, query, response):

    memory_key = f"user:{user_id}:history"

    conversation = {
        "query": query,
        "response": response
    }

    redis_client.rpush(
        memory_key,
        json.dumps(conversation)
    )


def load_conversation_history(user_id):

    memory_key = f"user:{user_id}:history"

    history = redis_client.lrange(
        memory_key,
        0,
        -1
    )

    parsed_history = [
        json.loads(item)
        for item in history
    ]

    return parsed_history