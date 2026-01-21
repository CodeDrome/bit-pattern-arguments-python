import bitoptions as bo


def main():

    print("-----------------")
    print("| codedrome.com |")
    print("| Bit Options   |")
    print("-----------------\n")

    bo.dosomething(opts=bo.options.HEADER | 
                        bo.options.FOOTER | 
                        bo.options.PAGENUMBERS)


if __name__ == "__main__":

    main()