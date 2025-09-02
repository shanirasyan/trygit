"""# AES File Encryption/Decryption Tool

<p align="center">
  <img alt="title image" src="https://github.com/LiterallyEthical/aes-file-encryption/blob/main/images/title_image.png"  height="550">
</p>

A simple command line tool that encrypts and decrypts files using AES encryption and stores the key in a separate file.

## Installation

In order to run the script successfully, **pycryptodome** library need to be installed.

* You can install it using pip by running the following command in your terminal or command prompt:
    ```md
    pip3 install pycryptodome
    ```
- You can install it using pip by running the following command in your terminal or command prompt:

* If you are using python3 or newer version, use this instead:
    ```md
    pip install pycryptodome
    ```
  ```md
  pip3 install pycryptodome
  ```

- If you are using python3 or newer version, use this instead:
  ```md
  pip install pycryptodome
  ```

## Usage

The tool can be used to encrypt and decrypt files. By default, it will encrypt a file, but you can use the -d or --decrypt option to decrypt a file.

To encrypt a file:

```md
python aes_file_encryption.py <file_path> <key_path>
```

To decyrpt a file:

```md
python aes_file_encryption.py -d <file_path> <key_path>
```
@@ -40,6 +48,7 @@ When decrypting a file, the decrypted version of the file will be stored in the
```md
python aes_file_encryption.py documents/sample.txt keys sample.key
```

This command will encrypt the file "sample.txt" located in the "documents" directory and store the key in a file called "sample.key" located in the "keys" directory.

```md
@@ -49,6 +58,7 @@ python aes_file_encryption.py -d documents/sample.txt.aes keys/sample.key
This command will decrypt the file "sample.txt.aes" located in the "documents" directory using the key stored in "sample.key" located in the "keys" directory.

## Support

If you have any issues or questions, please feel free to contact me at ibrahimtahaistikbal@gmail.com

## Disclaimer
@@ -58,4 +68,3 @@ This tool is intended for legitimate and legal use only. Any unauthorized use of
## References

This tool is based on pycrypto library, you can find more information about it in their website https://www.dlitz.net/software/pycrypto/"""