"""Tokenize the sentences and create features for testing with a CRF based POS model."""
# Here the data is in CoNLL format where each line is a token.
from argparse import ArgumentParser
from re import search
import os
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


def convert_ssf_lines_into_conll(ssf_lines):
    """
    Convert SSF lines into CoNLL format.
    """
    conll_lines = []
    for ssf_line in ssf_lines:
        # Perform the conversion logic here
        if not ssf_line.strip():
            conll_lines.append(ssf_line)
        elif search('<.*?Sentence.*?>', ssf_line):
            continue
        else:
            # Extract the token and its features
            parts = ssf_line.strip().split('\t')
            assert search('^\d+\.?\d*$', parts[0]), "Expected first part to be a token or chunk address"
            token = parts[1]
            conll_lines.append(token)
    return conll_lines


def find_sentences_in_text(lines):
    """
    Find sentences from ConLL format data.

    Args:
    lines: Lines read from file

    Returns:
    sentences: Sentences formed from the lines
    """
    temp_line, sentences = [], []
    for line in lines:
        line = line.strip()
        if line:
            temp_line.append(line)
        else:
            if temp_line:
                sentences.append('\n'.join(temp_line))
            temp_line = []
    if temp_line:
        sentences.append('\n'.join(temp_line))
        temp_line = []
    return sentences


def read_file_and_find_features_from_sentences(file_path):
    """
    Read lines from file and find the features.

    Args:
    file_path: Enter the file path

    Returns:
    """
    features_string = ''
    lines = read_lines_from_file(file_path)
    conll_lines = convert_ssf_lines_into_conll(lines)
    sentences_found = find_sentences_in_text(conll_lines)
    features_string = find_features_from_sentences(sentences_found)
    return features_string


def find_features_from_sentences(sentences):
    """
    Find features for all the sentences.

    Args:
    sentences: Sentences read from file

    Returns:
    features: Features of all tokens for each sentence combined for all the sentences
    """
    prefix_len = 4
    suffix_len = 7
    features = ''
    for sentence in sentences:
        sentence_features = ''
        for line in sentence.split('\n'):
            if line.strip():
                token = line.strip()
                sentence_features += token + '\t'
                for i in range(1, prefix_len + 1):
                    sentence_features += affix_feats(token, i, 0) + '\t'
                for i in range(1, suffix_len + 1):
                    sentence_features += affix_feats(token, i, 1) + '\t'
                sentence_features = sentence_features + 'LESS\n' if len(token) <= 4 else sentence_features + 'MORE\n'
        if sentence_features.strip():
            features += sentence_features + '\n'
    return features


def affix_feats(token, length, type_aff):
    """
    Find features related to affixes.

    :param line: extract the token and its corresponding suffix list depending on its length
    :param token: the token in the line
    :param length: length of affix
    :param type: 0 for prefix and 1 for suffix
    :return suffix: returns the suffix
    """
    if len(token) < length:
        return 'NULL'
    else:
        if type_aff == 0:
            return token[:length]
        else:
            return token[len(token) - length:]


def write_file(out_path, data):
    """
    Write text to file.

    Args:
    out_path: Enter the path of the output file
    data: Enter the token features of sentence separated by a blank line

    Returns:
    None
    """
    with open(out_path, 'w', encoding='utf-8') as file_write:
        file_write.write(data)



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
                features = read_file_and_find_features_from_sentences(input_path)
                output_path = os.path.join(args.out, file.replace(".txt", "-features-for-pos.txt"))
                write_file(output_path, features)
    else:
        features = read_file_and_find_features_from_sentences(args.inp)
        write_file(args.out, features)


if __name__ == '__main__':
    main()
