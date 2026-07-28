from .embed import get_vectorstore
from .rbac import ROLE_PERMISSIONS


def get_retriever(role, k=8):

    if role not in ROLE_PERMISSIONS:
        raise ValueError(f"Unknown role: {role}")

    allowed_departments = ROLE_PERMISSIONS[role]

    vectorstore = get_vectorstore()

    if len(allowed_departments) == 1:

        metadata_filter = {
        "department": {"$in": allowed_departments}
    }

    else:

        metadata_filter = {
            "$or": [
                {"department": {"$eq": dept}}
                for dept in allowed_departments
            ]
        }

    retriever = vectorstore.as_retriever(
        search_kwargs={
            "k": k,
            "filter": metadata_filter,
        }
    )

    return retriever