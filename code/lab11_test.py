import pytest
from lab11_rdiagne import RotationAdjust

def test_RotationAdjust_with_correct_input():
    assert RotationAdjust(100)==100
    assert RotationAdjust(460)==100
    assert RotationAdjust(820)==100
    assert RotationAdjust(-100)==260
    assert RotationAdjust(-460)==260
    assert RotationAdjust(-820)==260

def test_RotationAdjust_with_nonnumeric_input():
    assert RotationAdjust("hello")==None    

    
    

