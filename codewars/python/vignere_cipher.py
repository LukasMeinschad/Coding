""" 
Goal is to write a function that can deduce which key was used during a Vigenere cipher encryption

General structure:

+ Vignere Cipher is a deciphering method that uses a series of interwoven Caesar ciphers based on the letters of a keyword.

One example *attacking tonight* with the key *oculorhinolaryngology* would do:

+ first letter is a is shifted by 14 position (because of o) becomes o
+ second letter t is shifted by 2 position (because of c) becomes v
+ third letter t is shifted by 20 position (because of u) becomes n

So we want to deduce the key given the cipher text and the length of the key

Generally the key is selected and then repeated to match the length of the plaintext.
"""


import string
import math
def get_keyword(ciphertext, key_len):
    """ 
    Deciphers a Vignere Cypher
    1. Clean the cypertext
    2. Split into keylength columns
    """
    translator = str.maketrans('', '', string.punctuation + string.whitespace)
    cleaned = ciphertext.translate(translator)
    chunk_size = math.ceil(len(cleaned) / key_len)
    cols = [cleaned[i: i + chunk_size] for i in range(0, len(cleaned), chunk_size)]
    print(cols)
    



ciphertext = "hello this is a cyphertext."
key = "hello"
get_keyword(ciphertext, 6)