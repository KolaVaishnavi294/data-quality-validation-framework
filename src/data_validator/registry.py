from src.data_validator.expectations.not_null import NotNullExpectation
from src.data_validator.expectations.unique import UniqueExpectation
from src.data_validator.expectations.datatype import TypeExpectation
from src.data_validator.expectations.in_set import InSetExpectation
from src.data_validator.expectations.between import BetweenExpectation
from src.data_validator.expectations.mean_between import MeanBetweenExpectation
from src.data_validator.expectations.row_count import RowCountExpectation

EXPECTATION_REGISTRY = {

    "expect_column_to_not_be_null":
        NotNullExpectation,

    "expect_column_values_to_be_unique":
        UniqueExpectation,

    "expect_column_values_to_be_of_type":
        TypeExpectation,

    "expect_column_values_to_be_in_set":
        InSetExpectation,

    "expect_column_values_to_be_between":
        BetweenExpectation,

    "expect_column_mean_to_be_between":
        MeanBetweenExpectation,

    "expect_table_row_count_to_be_between":
        RowCountExpectation
}