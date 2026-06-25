import argparse
import json
import os

from gendiff import generate_diff


def main():
    #file1 = json.load(open('gendiff/data/file1.json'))
    #file2 = json.load(open('gendiff/data/file2.json'))

    parser = argparse.ArgumentParser(description="Compares two configuration files and shows a difference.")
    parser.add_argument("first_file")
    parser.add_argument("second_file")
    parser.add_argument("-f", "--format", metavar='FORMAT', help="set format of output")

    args = parser.parse_args()
    file1 = json.load(open(args.first_file))
    file2 = json.load(open(args.second_file))

    #print(file1, file2)

    parser.parse_args()

    diff = generate_diff(file1, file2)
    print(diff)

if __name__ == "__main__":
    main()