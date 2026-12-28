import struct

__all__ = ["p32", "p64", "u32", "u64"]

# GENERAL PACKING FUNCTION

def packing(size: int, data, endian: str, pack_fn = struct.pack):
    endian = '>' if endian=="big" else '<';
    try:
        return pack_fn(f'{endian}{size}', data)

    except (struct.error, ValueError, TypeError) as e:
        raise RuntimeError(
                f"Failed to {"pack" if pack_fn == struct.pack else "unpack"} {data!r} with format '{endian}{size}'"
                ) from e

# p32/p64 - packing

def p32(data, endian="little", sign="unsigned"):
    size = 'I' if sign == "unsigned" else 'i'
    return packing(size,data,endian)

def p64(data, endian="little", sign="unsigned"):
    size = 'Q' if sign == "unsigned" else 'q'
    return packing(size,data,endian) 

# u32/u64 - unpacking

def u32(buffer, endian="little", sign="unsigned"):
    size = 'I' if sign == "unsigned" else 'i'
    return packing(size,buffer,endian, struct.unpack)

def u64(buffer, endian="little", sign="unsigned"):
    size = 'Q' if sign == "unsigned" else 'q'
    return packing(size,buffer,endian, struct.unpack) 


