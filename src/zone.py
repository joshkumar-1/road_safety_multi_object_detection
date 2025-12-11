from shapely.geometry import Point, Polygon

def check_zone_violation(point, polygon):
    # point: (x,y), polygon: list of (x,y)
    try:
        p = Point(point)
        poly = Polygon(polygon)
        return poly.contains(p)
    except Exception:
        return False
