from collections import namedtuple

Options = namedtuple("Options", 
                     "HEADER, " \
                     "FOOTER, " \
                     "DATE, " \
                     "TITLE, " \
                     "PAGENUMBERS, " \
                     "BYLINE, " \
                     "CENTRE_HORIZ, " \
                     "CENTRE_VERT,")

options = Options(1,2,4,8,16,32,64,128)


def dosomething(opts: int = 0) -> None:

    # print the opts argument fomatted as binary padded to 8 bits
    print(f"opts = {opts:08b}")

    # iterate bits, printing decimal bit value and bit cast to Boolean
    for e in range(0,8):

        bit = 2**e
        print(f"{bit:3d} {bool(opts & bit)}")

    print()

    # check each bit and print appropriate message for each
    if opts & options.HEADER:
        print("header selected")
    else:
        print("header not selected")

    if opts & options.FOOTER:
        print("footer selected")
    else:
        print("footer not selected")

    if opts & options.DATE:
        print("date selected")
    else:
        print("date not selected")

    if opts & options.TITLE:
        print("title selected")
    else:
        print("title not selected")

    if opts & options.PAGENUMBERS:
        print("page numbers selected")
    else:
        print("page numbers not selected")

    if opts & options.BYLINE:
        print("byline selected")
    else:
        print("byline not selected")

    if opts & options.CENTRE_HORIZ:
        print("centre horizontal selected")
    else:
        print("centre horizontal not selected")

    if opts & options.CENTRE_VERT:
        print("centre vertical selected")
    else:
        print("centre vertical not selected")