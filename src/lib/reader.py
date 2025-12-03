def reader(input):
    """
    Docstring for reader
    
    :param input: the file to input (from the directory of the day)
    """

    prefix = f"src/inputs/"

    file = open(prefix + input)

    with file:
        for line in file:
            print(line)