import dao


def get_user(uid):
    """业务层：不做校验，原样往下传。"""
    return dao.fetch_by_id(uid)
