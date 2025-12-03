def reader(input):
    """
    Docstring for reader
    
    :param input: the file to input (from the directory of the day)
    """

    prefix = "src/inputs/"

    file = open(prefix + input + ".txt")

    with file:
        for line in file:
            print(line)