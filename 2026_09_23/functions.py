def should_favorite(listens: int, feature_is_toggled:bool) -> bool:
    if listens > 5:
        if feature_is_toggled:
            return True
    else:
        return False
