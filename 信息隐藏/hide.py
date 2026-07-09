import shutil
import os
import argparse


class Hide:
    def __init__(self, input_bmp, output_bmp=None, secret=None):
        self.input = input_bmp
        if not os.path.isfile(self.input):
            raise FileNotFoundError(self.input)

        with open(self.input, "rb") as f:
            # 检查文件头
            if f.read(2) != b"BM":
                raise ValueError(f"{self.input} is not a valid BMP file")
            # 读取偏移量
            f.seek(10)
            self.bfoffset = int.from_bytes(f.read(4), byteorder="little")
            # 获取图片大小
            f.seek(18)
            self.width = int.from_bytes(f.read(4), byteorder="little")
            self.height = int.from_bytes(f.read(4), byteorder="little", signed=True)
            # 获取位深度
            f.read(2)
            self.bitcount = int.from_bytes(f.read(2), byteorder="little")

            if self.bitcount != 24:
                raise ValueError(f"{self.input} is not a 24-bit BMP file")

            self.height_abs = abs(self.height)

        self.output = output_bmp
        self.secret = secret

    def _bytes_to_bits(self, data):
        # 将字节数据转化为比特流
        bits = []
        for byte in data:
            for i in range(7, -1, -1):
                bits.append((byte >> i) & 1)
        return bits

    def capacity_bytes(self):
        """返回可隐藏文本的字节数，不包含前置的4字节长度字段"""
        file_size = os.path.getsize(self.input)
        capacity_bits = file_size - self.bfoffset
        payload_bits = capacity_bits - 32
        return max(0, payload_bits // 8)

    def hide(self):
        if not self.output:
            raise ValueError("output_bmp is required")
        if self.secret is None:
            raise ValueError("secret is required")

        shutil.copyfile(self.input, self.output)

        secret_data = self.secret.encode("utf-8")
        length_bytes = len(secret_data).to_bytes(4, byteorder="big")
        data = length_bytes + secret_data
        bits = self._bytes_to_bits(data)

        with open(self.output, "r+b") as f:
            f.seek(0, os.SEEK_END)
            capacity = f.tell() - self.bfoffset

            if len(bits) > capacity:
                raise ValueError(
                    f"Secret is too large for this BMP file: need {len(bits)} bits, "
                    f"capacity is {capacity} bits"
                )

            f.seek(self.bfoffset)

            for bit in bits:
                pos = f.tell()
                old_byte = f.read(1)

                if not old_byte:
                    raise ValueError("Unexpected end of file")

                value = old_byte[0]  # 获取字节的整数值
                value = (value & 0xFE) | bit

                f.seek(pos)
                f.write(bytes([value]))

        return self.output

    def extract(self):
        target = self.output or self.input
        if not os.path.isfile(target):
            raise FileNotFoundError(target)

        with open(target, "rb") as f:
            f.seek(self.bfoffset)

            length = 0
            for _ in range(32):
                raw = f.read(1)
                if not raw:
                    raise ValueError("Cannot read hidden message length")
                byte = raw[0]
                length = (length << 1) | (byte & 1)

            if length > self.capacity_bytes():
                raise ValueError(
                    f"Hidden message length looks invalid: {length} bytes, "
                    f"capacity is {self.capacity_bytes()} bytes"
                )

            secret_bytes = bytearray()

            for _ in range(length):
                value = 0
                for _ in range(8):
                    raw = f.read(1)
                    if not raw:
                        raise ValueError("Unexpected end of file while extracting secret")
                    byte = raw[0]
                    value = (value << 1) | (byte & 1)
                # 每8个bit组合为一个字符
                secret_bytes.append(value)

            return secret_bytes.decode("utf-8")


def build_parser():
    parser = argparse.ArgumentParser(description="24-bit BMP LSB information hiding tool")
    subparsers = parser.add_subparsers(dest="command")

    hide_parser = subparsers.add_parser("hide", help="hide text into a 24-bit BMP")
    hide_parser.add_argument("input_bmp", help="source 24-bit BMP path")
    hide_parser.add_argument("output_bmp", help="output BMP path")
    hide_parser.add_argument("secret", help="text to hide")

    extract_parser = subparsers.add_parser("extract", help="extract hidden text from a BMP")
    extract_parser.add_argument("bmp", help="BMP path containing hidden text")

    info_parser = subparsers.add_parser("info", help="show BMP information and capacity")
    info_parser.add_argument("bmp", help="24-bit BMP path")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "hide":
        hider = Hide(args.input_bmp, args.output_bmp, args.secret)
        hider.hide()
        print(f"Hidden successfully: {args.output_bmp}")
        return

    if args.command == "extract":
        hider = Hide(args.bmp)
        print(hider.extract())
        return

    if args.command == "info":
        hider = Hide(args.bmp)
        print(f"File: {hider.input}")
        print(f"Size: {hider.width} x {hider.height_abs}")
        print(f"Bit depth: {hider.bitcount}")
        print(f"Pixel data offset: {hider.bfoffset}")
        print(f"Text capacity: {hider.capacity_bytes()} bytes")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
