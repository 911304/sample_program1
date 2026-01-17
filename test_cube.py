from cube import find_cube

def test_cube_case1():
    expected_output = (
        "Number:2\n"
        "Cube:8"
    )
    assert find_cube(2) == expected_output

def test_cube_case2():
    expected_output = (
        "Number:3\n"
        "Cube:27"
    )
    assert find_cube(3) == expected_output

def test_cube_case3():
    expected_output = (
        "Number:5\n"
        "Cube:125"
    )
    assert find_cube(5) == expected_output
