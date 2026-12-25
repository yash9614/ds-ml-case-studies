import json
import pandas as pd

def parse_dynamic_price_range(df: pd.DataFrame) -> pd.DataFrame:
    """Extract rows for DynamicPriceRange.csv (ApplyDynamicPriceRange only)."""
    records = []
    subset = df[df["EventName"] == "DynamicPrice_Result"]

    for _, row in subset.iterrows():
        payload = json.loads(row["Payload"])
        if payload.get("provider") != "ApplyDynamicPriceRange":
            continue

        algo = payload["algorithmOutput"]
        records.append({
            "Provider": payload["provider"],
            "OfferId": payload["offerId"],
            "MinGlobal": algo["min_global"],
            "MinRecommended": algo["min_recommended"],
            "MaxRecommended": algo["max_recommended"],
            "DifferenceMinRecommendMinTheory": algo["differenceMinRecommendMinTheory"],
            "EnqueuedTimeSP": row["EnqueuedTimeUtc"].strftime("%d/%m/%Y"),
        })

    return pd.DataFrame(records)


def parse_dynamic_price_option(df: pd.DataFrame) -> pd.DataFrame:
    """Extract rows for DynamicPriceOption.csv (ApplyDynamicPricePerOption only)."""
    records = []
    subset = df[df["EventName"] == "DynamicPrice_Result"]

    for _, row in subset.iterrows():
        payload = json.loads(row["Payload"])
        if payload.get("provider") != "ApplyDynamicPricePerOption":
            continue

        provider = payload["provider"]
        offer_id = payload["offerId"]
        enqueued = row["EnqueuedTimeUtc"].strftime("%d/%m/%Y")

        for opt in payload["algorithmOutput"]:
            records.append({
                "Provider": provider,
                "OfferId": offer_id,
                "UniqueOptionId": opt["uniqueOptionId"],
                "BestPrice": opt["bestPrice"],
                "EnqueuedTimeSP": enqueued,
            })

    return pd.DataFrame(records)


def parse_curated_offer_options(df: pd.DataFrame) -> pd.DataFrame:
    """Extract rows for CuratedOfferOptions.csv."""
    records = []
    subset = df[df["EventName"] == "CurateOffer_Result"]

    for _, row in subset.iterrows():
        payload = json.loads(row["Payload"])  # list
        enqueued = row["EnqueuedTimeUtc"].strftime("%d/%m/%Y")

        for el in payload:
            curation_provider = el["curationProvider"]
            offer_id = el["offerId"]
            dealer_id = el["dealerId"]

            for option in el["options"]:
                record = {
                    "CurationProvider": curation_provider,
                    "OfferId": offer_id,
                    "DealerId": dealer_id,
                    "UniqueOptionId": option["uniqueOptionId"],
                    "OptionId": option["optionId"],
                    "IsMobileDealer": option["isMobileDealer"],
                    "IsOpen": option["isOpen"],
                    "Eta": option["eta"],
                    "ChamaScore": option["chamaScore"],
                    "ProductBrand": option["productBrand"],
                    "IsWinner": option["isWinner"],
                    "MinimumPrice": option["minimumPrice"],
                    "MaximumPrice": option["maximumPrice"],
                    "DynamicPrice": option["dynamicPrice"],
                    "FinalPrice": option["finalPrice"],
                    "EnqueuedTimeSP": enqueued,
                }

                # Optional defeat fields
                if "defeatPrimaryReason" in option:
                    record["DefeatPrimaryReason"] = option["defeatPrimaryReason"]
                    record["DefeatReasons"] = option["defeatReasons"]
                else:
                    record["DefeatPrimaryReason"] = ""
                    record["DefeatReasons"] = ""

                records.append(record)

    return pd.DataFrame(records)
