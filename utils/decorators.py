import time
import logging
from functools import wraps
import allure

from utils.helpers import config

logger = logging.getLogger(__name__)


def retry(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        max_attempts = config()['retry']['max_attempts']
        backoff_factor = config()['retry']['backoff_factor']
        attempts = 0

        while attempts < max_attempts:
            try:
                with allure.step(f"Attempt {attempts + 1}/{max_attempts} for {func.__name__}"):
                    result = func(*args, **kwargs)
                    allure.attach(f"Success on attempt {attempts + 1}", name="Retry Outcome",
                                  attachment_type=allure.attachment_type.TEXT)
                    return result
            except Exception as e:
                attempts += 1
                backoff = backoff_factor * (2 ** (attempts - 1))
                retry_log = (
                    f"Attempt {attempts}/{max_attempts} failed for {func.__name__}. "
                    f"Exception: {type(e).__name__} - {str(e)}. "
                    f"Retrying in {backoff} seconds..."
                )
                logger.warning(retry_log)
                allure.attach(retry_log, name=f"Retry {attempts} Failure", attachment_type=allure.attachment_type.TEXT)
                if attempts == max_attempts:
                    error_log = (
                        f"Max retries ({max_attempts}) reached for {func.__name__}. "
                        f"Final exception: {type(e).__name__} - {str(e)}"
                    )
                    logger.error(error_log)
                    allure.attach(error_log, name="Retry Failure", attachment_type=allure.attachment_type.TEXT)
                    raise
                time.sleep(backoff)
        return None

    return wrapper


def validate_delay(expected_delay):
    import time
    from functools import wraps

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            func(*args, **kwargs)
            elapsed = time.time() - start

            if not (expected_delay <= elapsed <= expected_delay + 1):
                raise AssertionError(
                    f"Expected delay ~{expected_delay}s, but got {elapsed:.2f}s"
                )
        return wrapper
    return decorator
