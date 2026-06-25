import re

TOKEN_SPEC = [

    ('KEYWORD',
     r'\b(kalo|atawa|selame|ulang|ampe|balik|iye|kaga|kosong|ame|ato|bukan)\b'),

   ('BUILTIN',
    r'\b(cetakkin|ambilin|buletin|koma|tulisan|panjang)\b'),

    ('NUMBER', r'\d+'),

    ('STRING', r'"[^"]*"'),

    ('IDENTIFIER', r'[a-zA-Z_]\w*'),

   ('OPERATOR',  r'==|!=|>=|<=|\+|-|\*|/|>|<|=|\b(tambah|kurang|kali|bagi)\b'),

    ('DELIMITER', r'[;(),]'),

    ('SKIP', r'[ \t\n]+')
]


def lexer(code):

    tokens = []

    while code:

        match = None

        for token_type, pattern in TOKEN_SPEC:

            regex = re.compile(pattern)

            match = regex.match(code)

            if match:

                text = match.group(0)

                if token_type != "SKIP":
                    tokens.append((token_type, text))

                code = code[len(text):]

                break

        if not match:
            raise SyntaxError(
                f"Karakter tidak dikenal: {code[0]}"
            )

    # WAJIB
    tokens.append(("EOF", "EOF"))

    return tokens