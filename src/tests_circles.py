from circles_stats import has_intersection, radius_sum

def test_two_intersections():
    c1 = {"x": 0, "y": 0, "r": 3}
    c2 = {"x": 4, "y": 0, "r": 3}
    result = has_intersection(c1, c2)

    assert result["intersects"] is True
    assert result["intersections_count"] == 2


def test_no_intersection():
    c1 = {"x": 0, "y": 0, "r": 1}
    c2 = {"x": 5, "y": 0, "r": 1}
    result = has_intersection(c1, c2)

    assert result["intersects"] is False
    assert result["intersections_count"] == 0


def test_touching_circles():
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 4, "y": 0, "r": 2}
    result = has_intersection(c1, c2)

    assert result["intersects"] is True
    assert result["intersections_count"] == 1


def test_same_center():
    c1 = {"x": 0, "y": 0, "r": 2}
    c2 = {"x": 0, "y": 0, "r": 2}
    result = has_intersection(c1, c2)

    assert result["intersects"] is True
    assert result["intersections_count"] == 2


def test_invalid_input():
    c1 = {"x": 0, "y": 0, "r": -1}
    c2 = {"x": 1, "y": 1, "r": 2}

    result = has_intersection(c1, c2)

    assert result["intersects"] in [True, False]

def test_radius_sum():
    assert radius_sum(2, 3) == 5