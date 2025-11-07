
def RotationAdjust(rotation):
    full_rotation=360
    try:
        rotation=float(rotation)
    except (ValueError) as e:
        return None
    
    while rotation> full_rotation:
        rotation-=full_rotation
    while rotation<0:
        rotation+=full_rotation
    
    return (rotation)
