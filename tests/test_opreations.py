import sys
import os 

sys.path.append(os.path.abspath("src"))

from src.math_opreations import add,sub


def test_add():
    assert add(2,3)==5
    assert add(2,1)==3
    


def test_sub():
    assert sub(5,3)==2
    assert sub(6,3)==3
    assert sub(8,5)==3

    