"""
Unit tests for the Programmer Calculator
"""

import unittest
import calculator


class TestParseNumber(unittest.TestCase):
    """Test number parsing functionality."""
    
    def test_parse_decimal(self):
        """Test parsing decimal numbers."""
        self.assertEqual(calculator.parse_number("42"), 42)
        self.assertEqual(calculator.parse_number("0"), 0)
        self.assertEqual(calculator.parse_number("999"), 999)
    
    def test_parse_hex(self):
        """Test parsing hexadecimal numbers."""
        self.assertEqual(calculator.parse_number("0x10"), 16)
        self.assertEqual(calculator.parse_number("0xFF"), 255)
        self.assertEqual(calculator.parse_number("0x0"), 0)
        self.assertEqual(calculator.parse_number("0xDEADBEEF"), 3735928559)
    
    def test_parse_binary(self):
        """Test parsing binary numbers."""
        self.assertEqual(calculator.parse_number("0b1010"), 10)
        self.assertEqual(calculator.parse_number("0b11111111"), 255)
        self.assertEqual(calculator.parse_number("0b0"), 0)
    
    def test_parse_octal(self):
        """Test parsing octal numbers."""
        self.assertEqual(calculator.parse_number("0o10"), 8)
        self.assertEqual(calculator.parse_number("0o77"), 63)
        self.assertEqual(calculator.parse_number("0o0"), 0)
    
    def test_parse_integer_passthrough(self):
        """Test that integers are returned as-is."""
        self.assertEqual(calculator.parse_number(42), 42)
        self.assertEqual(calculator.parse_number(0), 0)
    
    def test_parse_invalid(self):
        """Test that invalid input raises ValueError."""
        with self.assertRaises(ValueError):
            calculator.parse_number("invalid")
        with self.assertRaises(ValueError):
            calculator.parse_number("0xGHI")


class TestAddOperation(unittest.TestCase):
    """Test addition operation."""
    
    def test_add_decimal(self):
        """Test adding decimal numbers."""
        self.assertEqual(calculator.add(5, 3), 8)
        self.assertEqual(calculator.add(0, 0), 0)
        self.assertEqual(calculator.add(100, 200), 300)
    
    def test_add_hex(self):
        """Test adding hexadecimal numbers."""
        self.assertEqual(calculator.add("0x10", "0x20"), 48)
        self.assertEqual(calculator.add("0xFF", "0x01"), 256)
    
    def test_add_binary(self):
        """Test adding binary numbers."""
        self.assertEqual(calculator.add("0b1010", "0b0101"), 15)
        self.assertEqual(calculator.add("0b1111", "0b0001"), 16)
    
    def test_add_mixed(self):
        """Test adding mixed number formats."""
        self.assertEqual(calculator.add("0x10", 16), 32)
        self.assertEqual(calculator.add("0b1010", "0o12"), 20)


class TestSubOperation(unittest.TestCase):
    """Test subtraction operation."""
    
    def test_sub_decimal(self):
        """Test subtracting decimal numbers."""
        self.assertEqual(calculator.sub(10, 3), 7)
        self.assertEqual(calculator.sub(5, 5), 0)
        self.assertEqual(calculator.sub(0, 5), -5)
    
    def test_sub_hex(self):
        """Test subtracting hexadecimal numbers."""
        self.assertEqual(calculator.sub("0x20", "0x10"), 16)
        self.assertEqual(calculator.sub("0xFF", "0x0F"), 240)
    
    def test_sub_binary(self):
        """Test subtracting binary numbers."""
        self.assertEqual(calculator.sub("0b1111", "0b0101"), 10)


class TestBitwiseAnd(unittest.TestCase):
    """Test bitwise AND operation."""
    
    def test_and_decimal(self):
        """Test AND with decimal numbers."""
        self.assertEqual(calculator.and_op(12, 10), 8)  # 1100 & 1010 = 1000
        self.assertEqual(calculator.and_op(15, 7), 7)   # 1111 & 0111 = 0111
        self.assertEqual(calculator.and_op(0, 255), 0)
    
    def test_and_hex(self):
        """Test AND with hexadecimal numbers."""
        self.assertEqual(calculator.and_op("0xFF", "0x0F"), 15)
        self.assertEqual(calculator.and_op("0xF0", "0x0F"), 0)
    
    def test_and_binary(self):
        """Test AND with binary numbers."""
        self.assertEqual(calculator.and_op("0b1100", "0b1010"), 8)


class TestBitwiseOr(unittest.TestCase):
    """Test bitwise OR operation."""
    
    def test_or_decimal(self):
        """Test OR with decimal numbers."""
        self.assertEqual(calculator.or_op(12, 10), 14)  # 1100 | 1010 = 1110
        self.assertEqual(calculator.or_op(8, 4), 12)    # 1000 | 0100 = 1100
        self.assertEqual(calculator.or_op(0, 255), 255)
    
    def test_or_hex(self):
        """Test OR with hexadecimal numbers."""
        self.assertEqual(calculator.or_op("0xF0", "0x0F"), 255)
        self.assertEqual(calculator.or_op("0x00", "0xFF"), 255)
    
    def test_or_binary(self):
        """Test OR with binary numbers."""
        self.assertEqual(calculator.or_op("0b1100", "0b1010"), 14)


class TestBitwiseXor(unittest.TestCase):
    """Test bitwise XOR operation."""
    
    def test_xor_decimal(self):
        """Test XOR with decimal numbers."""
        self.assertEqual(calculator.xor(12, 10), 6)   # 1100 ^ 1010 = 0110
        self.assertEqual(calculator.xor(15, 15), 0)   # Same numbers = 0
        self.assertEqual(calculator.xor(0, 255), 255)
    
    def test_xor_hex(self):
        """Test XOR with hexadecimal numbers."""
        self.assertEqual(calculator.xor("0xFF", "0x0F"), 240)
        self.assertEqual(calculator.xor("0xAA", "0x55"), 255)
    
    def test_xor_binary(self):
        """Test XOR with binary numbers."""
        self.assertEqual(calculator.xor("0b1100", "0b1010"), 6)


class TestBitwiseNot(unittest.TestCase):
    """Test bitwise NOT operation."""
    
    def test_not_decimal(self):
        """Test NOT with decimal numbers."""
        self.assertEqual(calculator.not_op(0, 8), 255)      # 8-bit: ~0 = 0xFF
        self.assertEqual(calculator.not_op(255, 8), 0)      # 8-bit: ~0xFF = 0
        self.assertEqual(calculator.not_op(0, 32), 4294967295)  # 32-bit: ~0 = 0xFFFFFFFF
    
    def test_not_hex(self):
        """Test NOT with hexadecimal numbers."""
        self.assertEqual(calculator.not_op("0x00", 8), 255)
        self.assertEqual(calculator.not_op("0x0F", 8), 240)
    
    def test_not_binary(self):
        """Test NOT with binary numbers."""
        self.assertEqual(calculator.not_op("0b00001111", 8), 240)
    
    def test_not_different_bit_widths(self):
        """Test NOT with different bit widths."""
        self.assertEqual(calculator.not_op(0, 16), 65535)
        self.assertEqual(calculator.not_op(0, 4), 15)


class TestShiftLeft(unittest.TestCase):
    """Test left shift operation."""
    
    def test_shl_decimal(self):
        """Test left shift with decimal numbers."""
        self.assertEqual(calculator.shl(1, 3), 8)    # 1 << 3 = 8
        self.assertEqual(calculator.shl(5, 2), 20)   # 5 << 2 = 20
        self.assertEqual(calculator.shl(0, 5), 0)
    
    def test_shl_hex(self):
        """Test left shift with hexadecimal numbers."""
        self.assertEqual(calculator.shl("0x01", 4), 16)
        self.assertEqual(calculator.shl("0x0F", 4), 240)
    
    def test_shl_binary(self):
        """Test left shift with binary numbers."""
        self.assertEqual(calculator.shl("0b0001", 3), 8)


class TestShiftRight(unittest.TestCase):
    """Test right shift operation."""
    
    def test_shr_decimal(self):
        """Test right shift with decimal numbers."""
        self.assertEqual(calculator.shr(8, 3), 1)    # 8 >> 3 = 1
        self.assertEqual(calculator.shr(20, 2), 5)   # 20 >> 2 = 5
        self.assertEqual(calculator.shr(0, 5), 0)
    
    def test_shr_hex(self):
        """Test right shift with hexadecimal numbers."""
        self.assertEqual(calculator.shr("0x10", 4), 1)
        self.assertEqual(calculator.shr("0xF0", 4), 15)
    
    def test_shr_binary(self):
        """Test right shift with binary numbers."""
        self.assertEqual(calculator.shr("0b1000", 3), 1)


class TestFormatResult(unittest.TestCase):
    """Test result formatting."""
    
    def test_format_all(self):
        """Test formatting result in all formats."""
        result = calculator.format_result(42, 'all')
        self.assertEqual(result['dec'], 42)
        self.assertEqual(result['hex'], '0x2a')
        self.assertEqual(result['bin'], '0b101010')
        self.assertEqual(result['oct'], '0o52')
    
    def test_format_hex(self):
        """Test formatting result as hex."""
        self.assertEqual(calculator.format_result(255, 'hex'), '0xff')
    
    def test_format_bin(self):
        """Test formatting result as binary."""
        self.assertEqual(calculator.format_result(10, 'bin'), '0b1010')
    
    def test_format_oct(self):
        """Test formatting result as octal."""
        self.assertEqual(calculator.format_result(8, 'oct'), '0o10')
    
    def test_format_dec(self):
        """Test formatting result as decimal."""
        self.assertEqual(calculator.format_result(42, 'dec'), 42)


if __name__ == '__main__':
    unittest.main()
