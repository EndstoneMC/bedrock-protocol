"""Types relating to Molang."""

from enum import IntEnum, auto

from protocol import int16, sentinel, type, value

package = "bedrock.protocol"
java_package = "dev.endstone.protocol"
go_package = "github.com/EndstoneMC/bedrock-protocol/go/protocol"


@type(since=465)
class MolangVersion(IntEnum, int16):
    INVALID = -1
    BEFORE_VERSIONING = 0
    INITIAL = 1
    FIXED_ITEM_REMAINING_USE_DURATION_QUERY = 2
    EXPRESSION_ERROR_MESSAGES = value(3, since=471)
    UNEXPECTED_OPERATOR_ERRORS = value(4, since=471)
    CONDITIONAL_OPERATOR_ASSOCIATIVITY = value(5, since=486)
    COMPARISON_AND_LOGICAL_OPERATOR_PRECEDENCE = value(6, since=503)
    DIVIDE_BY_NEGATIVE_VALUE = value(7, since=567)
    FIXED_CAPE_FLAP_AMOUNT_QUERY = value(8, since=589)
    QUERY_BLOCK_PROPERTY_RENAMED_TO_STATE = value(9, since=618)
    DEPRECATE_OLD_BLOCK_QUERY_NAMES = value(10, since=622)
    DEPRECATED_SNIFFER_AND_CAMEL_QUERIES = value(11, since=630)
    LEAF_SUPPORTING_IN_FIRST_SOLID_BLOCK_BELOW = value(12, since=662)
    CARRYING_BLOCK_QUERY_ALL_ACTORS = value(13, since=827)
    NUM_VALID_VERSIONS = auto()
    LATEST = NUM_VALID_VERSIONS - 1
    HARDCODED_MOLANG = LATEST


class ExpressionOp(IntEnum, int16):
    UNKNOWN = -1
    LEFT_BRACE = 0
    RIGHT_BRACE = 1
    LEFT_BRACKET = 2
    RIGHT_BRACKET = 3
    LEFT_PARENTHESIS = 4
    RIGHT_PARENTHESIS = 5
    NEGATE = 6
    LOGICAL_NOT = 7
    ABS = 8
    ADD = 9
    ACOS = 10
    ASIN = 11
    ATAN = 12
    ATAN2 = 13
    CEIL = 14
    CLAMP = 15
    COPY_SIGN = 16
    COS = 17
    DIE_ROLL = 18
    DIE_ROLL_INT = 19
    DIV = 20
    EXP = 21
    FLOOR = 22
    HERMITE_BLEND = 23
    LERP = 24
    LERP_ROTATE = 25
    LN = 26
    MAX = 27
    MIN = 28
    MIN_ANGLE = 29
    MOD = 30
    MUL = 31
    POW = 32
    RANDOM = 33
    RANDOM_INT = 34
    ROUND = 35
    SIN = 36
    SIGN = 37
    SQRT = 38
    TRUNC = 39
    QUERY_FUNCTION = 40
    ARRAY_VARIABLE = 41
    CONTEXT_VARIABLE = 42
    ENTITY_VARIABLE = 43
    TEMP_VARIABLE = 44
    MEMBER_ACCESSOR = 45
    HASHED_STRING_HASH = 46
    GEOMETRY_VARIABLE = 47
    MATERIAL_VARIABLE = 48
    TEXTURE_VARIABLE = 49
    LESS_THAN = 50
    LESS_EQUAL = 51
    GREATER_EQUAL = 52
    GREATER_THAN = 53
    LOGICAL_EQUAL = 54
    LOGICAL_NOT_EQUAL = 55
    LOGICAL_OR = 56
    LOGICAL_AND = 57
    NULL_COALESCING = 58
    CONDITIONAL = 59
    CONDITIONAL_ELSE = 60
    FLOAT = 61
    PI = 62
    ARRAY = 63
    GEOMETRY = 64
    MATERIAL = 65
    TEXTURE = 66
    LOOP = 67
    FOR_EACH = 68
    BREAK = 69
    CONTINUE = 70
    ASSIGNMENT = 71
    POINTER = 72
    SEMICOLON = 73
    RETURN = 74
    COMMA = 75
    THIS = 76
    with value(since=800):
        INTERNAL_NON_EVALUATED_ARRAY = 77, "Internal_NonEvaluatedArray"
    with value(since=859):
        INVERSE_LERP = 78
        EASE_IN_QUAD = 79
        EASE_OUT_QUAD = 80
        EASE_IN_OUT_QUAD = 81
        EASE_IN_CUBIC = 82
        EASE_OUT_CUBIC = 83
        EASE_IN_OUT_CUBIC = 84
        EASE_IN_QUART = 85
        EASE_OUT_QUART = 86
        EASE_IN_OUT_QUART = 87
        EASE_IN_QUINT = 88
        EASE_OUT_QUINT = 89
        EASE_IN_OUT_QUINT = 90
        EASE_IN_SINE = 91
        EASE_OUT_SINE = 92
        EASE_IN_OUT_SINE = 93
        EASE_IN_EXPO = 94
        EASE_OUT_EXPO = 95
        EASE_IN_OUT_EXPO = 96
        EASE_IN_CIRC = 97
        EASE_OUT_CIRC = 98
        EASE_IN_OUT_CIRC = 99
        EASE_IN_BOUNCE = 100
        EASE_OUT_BOUNCE = 101
        EASE_IN_OUT_BOUNCE = 102
        EASE_IN_BACK = 103
        EASE_OUT_BACK = 104
        EASE_IN_OUT_BACK = 105
        EASE_IN_ELASTIC = 106
        EASE_OUT_ELASTIC = 107
        EASE_IN_OUT_ELASTIC = 108
    COUNT = sentinel()
