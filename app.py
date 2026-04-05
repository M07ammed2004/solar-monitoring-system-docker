import time # Import the time module to use the sleep function
import redis # Import the redis module to interact with Redis
cache = redis.Redis(host='redis-db' , port=6379) # Create a Redis client that connects to the Redis server at the specified host and port

def get_hit_count(): 
    return cache.incr('hits') # Increment the 'hits' key in Redis and return the new value
while True: 
    count = get_hit_count() 
    print(f"Solar Data Recieved! Total readings: {count}")
    time.sleep(5) # Sleep for 5 seconds before the next iteration of the loop
    
