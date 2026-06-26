from datetime import datetime


def generate_report(dataset_name, results):

    overall = bool(
        all(bool(r["success"]) for r in results)
    )

    return {

        "meta": {
            "timestamp":
                str(datetime.now().isoformat()),

            "dataset_name":
                str(dataset_name),

            "overall_success":
                bool(overall)
        },

        "results": results
    }