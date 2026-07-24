import hashlib
from typing import Dict, Any

class DocumentDeltaCalculator:
    """
    SHA256 Document Delta & Hash Difference Calculator.
    Calculates cryptographic content fingerprints to determine whether vector re-indexing is required.
    """

    def calculate_delta_fingerprint(self, doc_id: str, new_content: str, existing_hash: str = "") -> Dict[str, Any]:
        new_hash = hashlib.sha256(new_content.encode("utf-8")).hexdigest()
        content_changed = new_hash != existing_hash

        return {
            "doc_id": doc_id,
            "new_sha256_hash": new_hash,
            "previous_sha256_hash": existing_hash,
            "content_changed": content_changed,
            "reindex_required": content_changed
        }
