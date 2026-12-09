from solver.pipeline.system import ExpressionLooping


def main():
    user_text = input("Write equations separated with ';': ")
    looping = ExpressionLooping(user_text)
    looping.expressions_looping()
    looping.linear_result()


if __name__ == "__main__":
    main()
