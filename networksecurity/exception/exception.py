import sys
from networksecurity.loggin import logger
def error_message_detail(error, error_detail: sys):
    _, _, exc_tb = error_detail.exc_info()

    file_name = exc_tb.tb_frame.f_code.co_filename

    error_message = f"""
Error occurred in python script [{file_name}]
Line number [{exc_tb.tb_lineno}]
Error message [{str(error)}]
"""

    return error_message


class CustomException(Exception):

    def __init__(self, error_message, error_detail: sys):
        super().__init__(error_message)

        self.error_message = error_message_detail(
            error_message,
            error_detail
        )

    def __str__(self):
        return self.error_message


# Testing code
if __name__ == "__main__":

    try:
        print("Program Started")

        a = 10
        b = 0

        result = a / b

    except Exception as e:
        logger.logging.info(e)
        raise CustomException(e, sys)