import redis
import json

# =====================================================
# REDIS CLIENT
# =====================================================

try:

    redis_client = redis.Redis(

        host="localhost",

        port=6379,

        decode_responses=True
    )

    redis_client.ping()

    print(
        "Redis connected successfully."
    )

except Exception as e:

    print(
        f"Redis connection failed: {e}"
    )

    redis_client = None

# =====================================================
# SAVE CONVERSATION
# =====================================================

def save_conversation(

    user_id,

    query,

    response
):

    # =============================================
    # SAFE REDIS CHECK
    # =============================================

    if redis_client is None:

        print(
            "Redis unavailable. "
            "Skipping save."
        )

        return

    memory_key = (
        f"user:{user_id}:history"
    )

    conversation = {

        "query": query,

        "response": response
    }

    redis_client.rpush(

        memory_key,

        json.dumps(conversation)
    )

# =====================================================
# LOAD HISTORY
# =====================================================

def load_conversation_history(
    user_id
):

    # =============================================
    # SAFE REDIS CHECK
    # =============================================

    if redis_client is None:

        print(
            "Redis unavailable. "
            "Returning empty history."
        )

        return []

    memory_key = (
        f"user:{user_id}:history"
    )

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