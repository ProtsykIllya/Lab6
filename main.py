from decorator import replace_a_with_o


@replace_a_with_o
def get_message(text: str) -> str:
    return text


if __name__ == "__main__":
    sample = "Маленька казка про ластівку та галявину"
    print("Оригінал:  ", sample)
    print("Результат: ", get_message(sample))