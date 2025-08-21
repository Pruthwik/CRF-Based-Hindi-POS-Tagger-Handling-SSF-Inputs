"""Create SSF files from CRF predicted POS outputs."""
# Here the data is in CoNLL format where each line contains tokens with its features and predicted pos outputs.
from argparse import ArgumentParser
import os
from re import search
# input is the folder containing the SSF files


def read_lines_from_file(file_path):
    """
    Read lines from file.

    Args:
    file_path: Enter the file path

    Returns:
    lines: Lines from file
    """
    with open(file_path, 'r', encoding='utf-8') as file_read:
        return file_read.readlines()


def convert_conll_lines_into_ssf(conll_lines):
    """
    Convert lines from CONLL format to SSF format.

    Args:
    conll_lines: Lines in CONLL format

    Returns:
    lines: Lines in SSF format
    """
    ssf_lines = ["<Sentence id='1'>"]
    sentence_counter = 0
    token_counter = 1
    for line in conll_lines:
        if line.strip():
            # Convert each CONLL line to SSF format
            parts = line.strip().split('\t')
            assert len(parts) >= 2, "Expected at least token, its features, and its predicted tag"
            token = parts[0]
            predicted_pos = parts[-1]
            ssf_lines.append('\t'.join([str(token_counter), token, predicted_pos]))
            token_counter += 1
        else:
            if token_counter > 1:
                # Update the sentence counter
                sentence_counter += 1
                ssf_lines.append("</Sentence>")
                ssf_lines.append('')
                ssf_lines.append(f"<Sentence id='{sentence_counter + 1}'>")
                # Reset the token counter
                token_counter = 1
    if search(r'<Sentence id=\'\d+\'>', ssf_lines[-1]):
        ssf_lines.pop()
    return ssf_lines


def read_file_and_convert_to_ssf(file_path):
    """
    Read lines from file and find the features.

    Args:
    file_path: Enter the file path

    Returns:
    """
    conll_lines = read_lines_from_file(file_path)
    ssf_lines = convert_conll_lines_into_ssf(conll_lines)
    return ssf_lines


def write_lines_to_file(lines, file_path):
    """
    Write lines to a file.

    Args:
    lines: Enter the lines to write to the output file
    file_path: Enter the path of the output file

    Returns:
    None
    """
    with open(file_path, 'w', encoding='utf-8') as file_write:
        file_write.writelines('\n'.join(lines) + '\n')


def main():
    """
    Pass arguments and call functions here.
    """
    parser = ArgumentParser("This is a program to extract features for a CRF-based POS model from ConLL data.")
    parser.add_argument('--input', dest='inp', help="Add the input path from where tokens and its features will be extracted")
    parser.add_argument('--output', dest='out', help="Add the output file where the features will be saved")
    args = parser.parse_args()
    if not os.path.exists(args.inp):
        raise FileNotFoundError(f"The input path {args.inp} does not exist.")
    if os.path.isdir(args.inp):
        if not os.path.isdir(args.out):
            os.makedirs(args.out)
        for root, dirs, files in os.walk(args.inp):
            for file in files:
                input_path = os.path.join(root, file)
                ssf_lines = read_file_and_convert_to_ssf(input_path)
                output_path = os.path.join(args.out, file.replace("-token-and-pos.txt", "-pos.txt"))
                write_lines_to_file(ssf_lines, output_path)
    else:
        conll_lines = read_lines_from_file(args.inp)
        ssf_lines = convert_conll_lines_into_ssf(conll_lines)
        write_lines_to_file(ssf_lines, args.out)


if __name__ == '__main__':
    main()
