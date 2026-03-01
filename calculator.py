"""
Programmer Calculator
Supports hex, binary, octal, and decimal number parsing and bitwise operations.
"""


def parse_number(value):
    """
    Parse a number from string with support for hex (0x), binary (0b), octal (0o), and decimal.
    
    Args:
        value: String or integer representation of a number
        
    Returns:
        Integer value
        
    Raises:
        ValueError: If the value cannot be parsed
    """
    if isinstance(value, int):
        return value
    
    value = str(value).strip()
    
    try:
        # Python's int() handles 0x, 0b, 0o prefixes automatically with base 0
        return int(value, 0)
    except ValueError:
        raise ValueError(f"Cannot parse '{value}' as a number")


def add(a, b):
    """Add two numbers."""
    return parse_number(a) + parse_number(b)


def sub(a, b):
    """Subtract b from a."""
    return parse_number(a) - parse_number(b)


def and_op(a, b):
    """Bitwise AND operation."""
    return parse_number(a) & parse_number(b)


def or_op(a, b):
    """Bitwise OR operation."""
    return parse_number(a) | parse_number(b)


def xor(a, b):
    """Bitwise XOR operation."""
    return parse_number(a) ^ parse_number(b)


def not_op(a, bits=32):
    """
    Bitwise NOT operation.
    
    Args:
        a: Number to invert
        bits: Number of bits for the mask (default 32)
        
    Returns:
        Inverted value within the bit width
    """
    val = parse_number(a)
    # Create mask for specified bit width
    mask = (1 << bits) - 1
    return ~val & mask


def shl(a, shift):
    """
    Shift left operation.
    
    Args:
        a: Number to shift
        shift: Number of positions to shift left
        
    Returns:
        Shifted value
    """
    return parse_number(a) << parse_number(shift)


def shr(a, shift):
    """
    Shift right operation.
    
    Args:
        a: Number to shift
        shift: Number of positions to shift right
        
    Returns:
        Shifted value
    """
    return parse_number(a) >> parse_number(shift)


def format_result(value, output_format='all'):
    """
    Format result in multiple number systems.
    
    Args:
        value: Integer value to format
        output_format: 'all', 'hex', 'bin', 'oct', or 'dec'
        
    Returns:
        Formatted string
    """
    if output_format == 'all':
        return {
            'dec': value,
            'hex': hex(value),
            'bin': bin(value),
            'oct': oct(value)
        }
    elif output_format == 'hex':
        return hex(value)
    elif output_format == 'bin':
        return bin(value)
    elif output_format == 'oct':
        return oct(value)
    else:
        return value
