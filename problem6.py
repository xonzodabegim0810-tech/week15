#Retry Decorator
def retry(max_attempts=3):
    def my_func(func):
        def another_funct(*args, **kwargs):
            for i in range(max_attempts):
                try: 
                    return func(*args, **kwargs)
                except ConnectionError:
                    if i + 1 == max_attempts:
                        raise 
                    print(f'Attempt {i} failed, retrying...')
        return another_funct
    return my_func

@retry(3)
def fetch_data(url):
    fetch_data.count += 1
    if fetch_data.count <= 2:
        raise ConnectionError("timeout")
    return f"data from {url}"

fetch_data.count = 0

print(fetch_data("example.com"))
