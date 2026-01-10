# main.py

from src.ingestion.loader import load_items
from src.validation.validator import validate_item
from src.enrichment.enrich import enrich
from src.domain.registry import get_domain_components
from src.persistence.sqlite_store import SQLitePersistence
from src.config.paths import DOMAIN_INPUT_PATHS

# ---------- Core pipeline unit ----------
def process_item(item: dict, domain: str, evaluator, domain_adapter, store):
    """
    Processes a single item through the full pipeline.
    Returns final_output or None if validation fails.
    """

    item_id = item.get("id", "UNKNOWN")

    # 1. Validation (shape only)
    errors = validate_item(item)
    if errors:
        print(f"INVALID: {item_id} -> {errors}")
        return None

    # 2. Enrichment (LLM or stub)
    enriched_output = enrich(item)

    # 3. Evaluation (trust judgment)
    evaluation_result = evaluator.evaluate(item, enriched_output)

    # 4. Domain fallback / final output
    final_output = domain_adapter.handle_output(
        item=item,
        enriched_output=enriched_output,
        evaluation_result=evaluation_result
    )

    # 5. Persistence (append-only, fail-closed)
    store.persist(
        domain=domain,
        item_id=item_id,
        raw_input=item,
        enriched_output=enriched_output,
        evaluation_result=evaluation_result,
        final_output=final_output,
    )

    return final_output


# ---------- Batch orchestrator ----------
def main():
    DOMAIN = "video"  # or "product"

    # Load input data (source-agnostic)
    input_path = DOMAIN_INPUT_PATHS[DOMAIN]
    items = load_items(input_path)

    # Domain wiring (config, not logic)
    evaluator, domain_adapter = get_domain_components(DOMAIN)

    # Persistence layer (domain-agnostic)
    store = SQLitePersistence("data/executions.db")

    # Orchestrate batch
    for item in items:
        final_output = process_item(
            item=item,
            domain=DOMAIN,
            evaluator=evaluator,
            domain_adapter=domain_adapter,
            store=store
        )

        if final_output is not None:
            print(f"FINAL OUTPUT: {item.get('id')}")
            print(final_output)
            print("-" * 40)


# ---------- Execution entry ----------
if __name__ == "__main__":
    main()
