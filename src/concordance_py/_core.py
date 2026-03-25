from __future__ import annotations

from functools import lru_cache
from pathlib import Path
import re
import warnings

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
EXEMPT_NAICS = ("31-33", "44-45", "48-49")

CLASSIFICATION_INFO = {
    "HS": {
        "family": "HS",
        "token": "hs",
        "prefix": "HS",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS0": {
        "family": "HS",
        "token": "hs0",
        "prefix": "HS0",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS1": {
        "family": "HS",
        "token": "hs1",
        "prefix": "HS1",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS2": {
        "family": "HS",
        "token": "hs2",
        "prefix": "HS2",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS3": {
        "family": "HS",
        "token": "hs3",
        "prefix": "HS3",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS4": {
        "family": "HS",
        "token": "hs4",
        "prefix": "HS4",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS5": {
        "family": "HS",
        "token": "hs5",
        "prefix": "HS5",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "HS6": {
        "family": "HS",
        "token": "hs6",
        "prefix": "HS6",
        "digits": [6, 4, 2],
        "max_digit": 6,
    },
    "SITC1": {
        "family": "SITC",
        "token": "sitc1",
        "prefix": "SITC1",
        "digits": [5, 4, 3, 2, 1],
        "max_digit": 5,
    },
    "SITC2": {
        "family": "SITC",
        "token": "sitc2",
        "prefix": "SITC2",
        "digits": [5, 4, 3, 2, 1],
        "max_digit": 5,
    },
    "SITC3": {
        "family": "SITC",
        "token": "sitc3",
        "prefix": "SITC3",
        "digits": [5, 4, 3, 2, 1],
        "max_digit": 5,
    },
    "SITC4": {
        "family": "SITC",
        "token": "sitc4",
        "prefix": "SITC4",
        "digits": [5, 4, 3, 2, 1],
        "max_digit": 5,
    },
    "NAICS": {
        "family": "NAICS",
        "token": "naics",
        "prefix": "NAICS",
        "digits": [6, 5, 4, 3, 2],
        "max_digit": 6,
    },
    "NAICS2002": {
        "family": "NAICS",
        "token": "naics2002",
        "prefix": "NAICS2002",
        "digits": [6, 5, 4, 3, 2],
        "max_digit": 6,
    },
    "NAICS2007": {
        "family": "NAICS",
        "token": "naics2007",
        "prefix": "NAICS2007",
        "digits": [6, 5, 4, 3, 2],
        "max_digit": 6,
    },
    "NAICS2012": {
        "family": "NAICS",
        "token": "naics2012",
        "prefix": "NAICS2012",
        "digits": [6, 5, 4, 3, 2],
        "max_digit": 6,
    },
    "NAICS2017": {
        "family": "NAICS",
        "token": "naics2017",
        "prefix": "NAICS2017",
        "digits": [6, 5, 4, 3, 2],
        "max_digit": 6,
    },
    "ISIC2": {
        "family": "ISIC",
        "token": "isic2",
        "prefix": "ISIC2",
        "digits": [4, 3, 2, 1],
        "max_digit": 4,
    },
    "ISIC3": {
        "family": "ISIC",
        "token": "isic3",
        "prefix": "ISIC3",
        "digits": [4, 3, 2, 1],
        "max_digit": 4,
    },
    "ISIC3.1": {
        "family": "ISIC",
        "token": "isic31",
        "prefix": "ISIC3.1",
        "digits": [4, 3, 2, 1],
        "max_digit": 4,
    },
    "ISIC4": {
        "family": "ISIC",
        "token": "isic4",
        "prefix": "ISIC4",
        "digits": [4, 3, 2, 1],
        "max_digit": 4,
    },
    "BEC4": {
        "family": "BEC",
        "token": "bec4",
        "prefix": "BEC4",
        "digits": [3, 2, 1],
        "max_digit": 3,
    },
}

DESC_DATASETS = {
    "NAICS2002": "naics2002_desc",
    "NAICS2007": "naics2007_desc",
    "NAICS2012": "naics2012_desc",
    "NAICS2017": "naics2017_desc",
    "HS": "hs_desc",
    "HS0": "hs0_desc",
    "HS1": "hs1_desc",
    "HS2": "hs2_desc",
    "HS3": "hs3_desc",
    "HS4": "hs4_desc",
    "HS5": "hs5_desc",
    "HS6": "hs6_desc",
    "ISIC2": "isic2_desc",
    "ISIC3": "isic3_desc",
    "ISIC3.1": "isic3.1_desc",
    "ISIC4": "isic4_desc",
    "SITC1": "sitc1_desc",
    "SITC2": "sitc2_desc",
    "SITC3": "sitc3_desc",
    "SITC4": "sitc4_desc",
    "BEC4": "bec4_desc",
}

PRODUCT_DESC_DATASETS = {
    key: value
    for key, value in DESC_DATASETS.items()
    if key != "ISIC3.1" and key != "NAICS"
}
INTERMEDIATE_DESC_DATASETS = {
    key: value
    for key, value in DESC_DATASETS.items()
    if key != "ISIC3.1" and key != "NAICS"
}

DIRECT_NAICS_HS_BRIDGE = {
    "NAICS2002": "HS2",
    "NAICS2007": "HS3",
    "NAICS2012": "HS4",
    "NAICS2017": "HS5",
    "NAICS": "HS",
}
DIRECT_ISIC_HS_BRIDGE = {
    "ISIC2": "HS0",
    "ISIC3": "HS0",
    "ISIC3.1": "HS2",
    "ISIC4": "HS3",
}


def _dataset_names():
    return {path.stem for path in DATA_DIR.glob("*.parquet")}


@lru_cache(maxsize=None)
def _load_dataset(name):
    return pd.read_parquet(DATA_DIR / f"{name}.parquet")


def _info(name):
    key = name.upper()
    if key not in CLASSIFICATION_INFO:
        raise ValueError(f"Unsupported classification: {name}")
    return CLASSIFICATION_INFO[key]


def _family(name):
    return _info(name)["family"]


def _token(name):
    return _info(name)["token"]


def _prefix(name):
    return _info(name)["prefix"]


def _columns_for(name):
    return [f"{_prefix(name)}_{digit}d" for digit in _info(name)["digits"]]


def _max_column(name):
    return _columns_for(name)[0]


def _normalize_codes(sourcevar):
    if isinstance(sourcevar, str):
        raw = [sourcevar]
        scalar = True
    else:
        raw = list(sourcevar)
        scalar = False
    cleaned = []
    for value in raw:
        if value is None or pd.isna(value):
            cleaned.append(None)
        else:
            cleaned.append(str(value))
    return cleaned, scalar


def _restore_scalar(values, scalar):
    if scalar:
        return values[0] if values else None
    return values


def _unique_preserve_order(values):
    seen = set()
    out = []
    for value in values:
        if value not in seen:
            seen.add(value)
            out.append(value)
    return out


def _digit_message(name, digits):
    family = _family(name)
    if family == "HS":
        return "'sourcevar' only accepts 2, 4, 6-digit inputs for HS codes."
    if family == "NAICS":
        return "'sourcevar' only accepts 2 to 6-digit inputs for NAICS codes."
    if family == "SITC":
        return "'sourcevar' only accepts 1 to 5-digit inputs for SITC codes."
    if family == "ISIC":
        return "'sourcevar' only accepts 1 to 4-digit inputs for ISIC codes."
    return "'sourcevar' only accepts 1, 2, 3-digit inputs for BEC codes."


def _dest_digit_message(name):
    family = _family(name)
    if family == "HS":
        return "'dest_digit' only accepts 2, 4, 6-digit outputs for HS codes."
    if family == "NAICS":
        return "'dest_digit' only accepts 2 to 6-digit outputs for NAICS codes."
    if family == "SITC":
        return "'dest_digit' only accepts 1 to 5-digit outputs for SITC codes."
    if family == "ISIC":
        return "'dest_digit' only accepts 1 to 4-digit outputs for ISIC codes."
    return "'dest_digit' only accepts 1, 2, 3-digit outputs for BEC4 codes."


def _validated_input_digits(
    sourcevar, origin, allowed_digits=None, allow_exempt_naics=True
):
    codes = [code for code in sourcevar if code is not None]
    if _family(origin) == "NAICS" and allow_exempt_naics:
        codes_for_digits = [code for code in codes if code not in EXEMPT_NAICS]
        if (
            not codes_for_digits
            and codes
            and all(code in EXEMPT_NAICS for code in codes)
        ):
            codes_for_digits = ["31"]
    else:
        codes_for_digits = codes
    digits = sorted({len(code) for code in codes_for_digits})
    if len(digits) > 1:
        raise ValueError(
            "'sourcevar' has codes with different number of digits. Please ensure that input codes are at the same length."
        )
    if not digits:
        return None
    digit = digits[0]
    allowed = allowed_digits if allowed_digits is not None else _info(origin)["digits"]
    if digit not in allowed:
        raise ValueError(_digit_message(origin, allowed))
    return digit


def _validated_dest_digit(destination, dest_digit):
    if dest_digit not in _info(destination)["digits"]:
        raise ValueError(_dest_digit_message(destination))
    return dest_digit


def _warn_missing_codes(sourcevar, available_codes, origin):
    available = set(available_codes.dropna().astype(str).tolist())
    missing = _unique_preserve_order(
        [code for code in sourcevar if code is not None and code not in available]
    )
    if missing:
        warnings.warn(
            f"{origin} code(s): {', '.join(missing)} not found and returned NA. Please double check input code and classification.",
            stacklevel=2,
        )


def _load_desc_dataset(origin, mapping):
    key = origin.upper()
    if key not in mapping:
        raise ValueError("Conversion dictionary not available.")
    return _load_dataset(mapping[key]).copy()


def _exact_dataset_name(origin, destination):
    names = _dataset_names()
    token_origin = _token(origin)
    token_destination = _token(destination)
    for candidate in (
        f"{token_origin}_{token_destination}",
        f"{token_destination}_{token_origin}",
    ):
        if candidate in names:
            return candidate
    return None


def _filtered_naics_dataset_name(origin, destination):
    names = _dataset_names()
    if (
        _family(origin) == "NAICS"
        and origin != "NAICS"
        and _family(destination) in {"HS", "SITC"}
    ):
        candidate = f"{_token(destination)}_naics"
        return candidate if candidate in names else None
    if (
        _family(destination) == "NAICS"
        and destination != "NAICS"
        and _family(origin) in {"HS", "SITC"}
    ):
        candidate = f"{_token(origin)}_naics"
        return candidate if candidate in names else None
    return None


def _has_direct_edge(origin, destination):
    return (
        _exact_dataset_name(origin, destination) is not None
        or _filtered_naics_dataset_name(origin, destination) is not None
    )


def _filter_to_naics_version(df, naics_node):
    valid_codes = _load_desc_dataset(naics_node, DESC_DATASETS)
    valid_codes = set(
        valid_codes.loc[valid_codes["code"].str.len() == 6, "code"].tolist()
    )
    renamed = df.loc[df["NAICS_6d"].isin(valid_codes)].copy()
    renamed = renamed.rename(
        columns={
            "NAICS_6d": f"{_prefix(naics_node)}_6d",
            "NAICS_5d": f"{_prefix(naics_node)}_5d",
            "NAICS_4d": f"{_prefix(naics_node)}_4d",
            "NAICS_3d": f"{_prefix(naics_node)}_3d",
            "NAICS_2d": f"{_prefix(naics_node)}_2d",
        }
    )
    return renamed.drop_duplicates().reset_index(drop=True)


def _build_direct_edge(origin, destination):
    exact = _exact_dataset_name(origin, destination)
    if exact is not None:
        df = _load_dataset(exact).copy()
        columns = [
            column
            for column in (_columns_for(origin) + _columns_for(destination))
            if column in df.columns
        ]
        return df.loc[:, columns].copy()
    filtered = _filtered_naics_dataset_name(origin, destination)
    if filtered is None:
        raise ValueError("Conversion dictionary not available.")
    if _family(origin) == "NAICS":
        naics_node = origin
        other_node = destination
    else:
        naics_node = destination
        other_node = origin
    df = _filter_to_naics_version(_load_dataset(filtered).copy(), naics_node)
    columns = [
        column
        for column in (_columns_for(other_node) + _columns_for(naics_node))
        if column in df.columns
    ]
    return df.loc[:, columns].copy()


def _route(origin, destination):
    if origin == destination:
        raise ValueError("Conversion dictionary not available.")
    if _has_direct_edge(origin, destination):
        return [origin, destination]
    family_origin = _family(origin)
    family_destination = _family(destination)
    if family_origin == family_destination:
        raise ValueError("Conversion dictionary not available.")
    family_pair = {family_origin, family_destination}
    if family_pair == {"HS", "ISIC"}:
        if family_origin == "HS" and origin != "HS":
            return [origin, "ISIC3", destination]
        if family_destination == "HS" and destination != "HS":
            return [origin, "ISIC3", destination]
    if family_pair == {"NAICS", "ISIC"}:
        bridge = (
            "ISIC3.1"
            if origin == "NAICS2002" or destination == "NAICS2002"
            else "ISIC4"
        )
        return [origin, bridge, destination]
    if family_pair == {"SITC", "ISIC"}:
        if family_origin == "SITC":
            if origin == "SITC1":
                mapping = {
                    "ISIC2": ["SITC2", "ISIC2"],
                    "ISIC3": ["SITC3", "ISIC3"],
                    "ISIC3.1": ["SITC3", "ISIC3", "ISIC3.1"],
                    "ISIC4": ["SITC3", "ISIC3", "ISIC4"],
                }
                return [origin, *mapping[destination]]
            if origin == "SITC2":
                mapping = {
                    "ISIC3": ["ISIC2", "ISIC3"],
                    "ISIC3.1": ["ISIC2", "ISIC3.1"],
                    "ISIC4": ["ISIC2", "ISIC4"],
                }
                return [origin, *mapping[destination]]
            if origin == "SITC3":
                mapping = {
                    "ISIC2": ["ISIC3", "ISIC2"],
                    "ISIC3.1": ["ISIC3", "ISIC3.1"],
                    "ISIC4": ["ISIC3", "ISIC4"],
                }
                return [origin, *mapping[destination]]
            mapping = {
                "ISIC2": ["SITC2", "ISIC2"],
                "ISIC3": ["SITC3", "ISIC3"],
                "ISIC3.1": ["SITC3", "ISIC3", "ISIC3.1"],
                "ISIC4": ["SITC3", "ISIC3", "ISIC4"],
            }
            return [origin, *mapping[destination]]
        if destination == "SITC1":
            mapping = {
                "ISIC2": ["SITC2", destination],
                "ISIC3": ["SITC3", destination],
                "ISIC3.1": ["ISIC3", "SITC3", destination],
                "ISIC4": ["ISIC3", "SITC3", destination],
            }
            return [origin, *mapping[origin]]
        if destination == "SITC2":
            mapping = {
                "ISIC3": ["ISIC2", destination],
                "ISIC3.1": ["ISIC2", destination],
                "ISIC4": ["ISIC2", destination],
            }
            return [origin, *mapping[origin]]
        if destination == "SITC3":
            mapping = {
                "ISIC2": ["ISIC3", destination],
                "ISIC3.1": ["ISIC3", destination],
                "ISIC4": ["ISIC3", destination],
            }
            return [origin, *mapping[origin]]
        mapping = {
            "ISIC2": ["SITC2", destination],
            "ISIC3": ["ISIC3", destination],
            "ISIC3.1": ["ISIC3", destination],
        }
        return [origin, *mapping[origin]]
    if family_pair == {"NAICS", "BEC"}:
        bridge = DIRECT_NAICS_HS_BRIDGE[
            origin if family_origin == "NAICS" else destination
        ]
        return [origin, bridge, destination]
    if family_pair == {"ISIC", "BEC"}:
        if family_origin == "ISIC":
            bridge = DIRECT_ISIC_HS_BRIDGE[origin]
            if origin == "ISIC3.1":
                return [origin, "ISIC3", bridge, destination]
            if origin == "ISIC4":
                return [origin, "ISIC3", bridge, destination]
            return [origin, bridge, destination]
        bridge = DIRECT_ISIC_HS_BRIDGE[destination]
        if destination == "ISIC3.1":
            return [origin, bridge, "ISIC3", destination]
        if destination == "ISIC4":
            return [origin, bridge, "ISIC3", destination]
        return [origin, bridge, destination]
    raise ValueError("Conversion dictionary not available.")


def _compose_route(route):
    if len(route) == 2:
        return _build_direct_edge(route[0], route[1])
    current = _build_direct_edge(route[0], route[1]).copy()
    for index in range(1, len(route) - 1):
        middle = route[index]
        next_node = route[index + 1]
        next_edge = _build_direct_edge(middle, next_node).copy()
        keep_columns = [
            column
            for column in ([_max_column(middle)] + _columns_for(next_node))
            if column in next_edge.columns
        ]
        current = current.merge(
            next_edge.loc[:, keep_columns], on=_max_column(middle), how="outer"
        )
    origin = route[0]
    destination = route[-1]
    selected = [
        column
        for column in (_columns_for(origin) + _columns_for(destination))
        if column in current.columns
    ]
    current = current.loc[:, selected].drop_duplicates().reset_index(drop=True)
    current = current.loc[
        ~(
            current[_max_column(origin)].isna()
            & current[_max_column(destination)].isna()
        )
    ].copy()
    current = current.sort_values(_max_column(origin), kind="stable").reset_index(
        drop=True
    )
    return current


def _build_dictionary(origin, destination):
    return _compose_route(_route(origin, destination))


def _prepare_matches(sourcevar, dictionary, origin_col, destination_col, origin_label):
    available = dictionary[origin_col]
    _warn_missing_codes(sourcevar, available, origin_label)
    subset = dictionary.loc[
        dictionary[origin_col].isin([code for code in sourcevar if code is not None]),
        [origin_col, destination_col],
    ].copy()
    subset.columns = [origin_label, "match"]
    subset["_order"] = range(len(subset))
    grouped = (
        subset.groupby([origin_label, "match"], dropna=False, sort=False)
        .agg(n=("match", "size"), _order=("_order", "min"))
        .reset_index()
    )
    grouped.loc[grouped["match"].isna(), "n"] = pd.NA
    grouped["_has_non_na"] = grouped.groupby(origin_label, dropna=False)["n"].transform(
        lambda series: series.notna().any()
    )
    grouped = grouped.loc[~(grouped["n"].isna() & grouped["_has_non_na"])].copy()
    grouped["n_sum"] = grouped.groupby(origin_label, dropna=False)["n"].transform("sum")
    grouped["weight"] = grouped["n"] / grouped["n_sum"]
    grouped = grouped.sort_values(
        [origin_label, "weight", "_order"], ascending=[True, False, True], kind="stable"
    )
    return grouped[[origin_label, "match", "weight"]].reset_index(drop=True)


def _trim_bec_matches_if_needed(matches_df, destination, dest_digit):
    if destination != "BEC4":
        return matches_df, False
    match_values = matches_df["match"].dropna().astype(str)
    if match_values.empty:
        return matches_df, False
    trimmed_lengths = match_values.str.rstrip("0").replace("", "0").str.len()
    if trimmed_lengths.min() >= dest_digit:
        return matches_df, False
    adjusted = matches_df.copy()
    adjusted["match"] = adjusted["match"].map(
        lambda value: None if pd.isna(value) else str(value).rstrip("0") or "0"
    )
    return adjusted, True


def _format_concord_output(sourcevar, matches_df, origin, scalar, all_matches):
    if all_matches:
        output = []
        for code in sourcevar:
            if code is None:
                output.append({"match": [None], "weight": [None]})
                continue
            subset = matches_df.loc[matches_df[origin] == code, ["match", "weight"]]
            if subset.empty:
                output.append({"match": [None], "weight": [None]})
            else:
                output.append(
                    {
                        "match": [
                            None if pd.isna(value) else str(value)
                            for value in subset["match"].tolist()
                        ],
                        "weight": [
                            None if pd.isna(value) else float(value)
                            for value in subset["weight"].tolist()
                        ],
                    }
                )
        return _restore_scalar(output, scalar)
    best = matches_df.groupby(origin, dropna=False, sort=False).head(1)
    mapping = {
        row[origin]: (None if pd.isna(row["match"]) else str(row["match"]))
        for _, row in best.iterrows()
    }
    output = [None if code is None else mapping.get(code) for code in sourcevar]
    return _restore_scalar(output, scalar)


def concord(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    origin = origin.upper()
    destination = destination.upper()
    if destination == "BEC4" and dest_digit > 3:
        dest_digit = 2
        warnings.warn(
            "BEC4 codes only accept 1, 2, 3-digit. 'dest_digit' was reset to 2.",
            stacklevel=2,
        )
    source_codes, scalar = _normalize_codes(sourcevar)
    if not source_codes:
        return [] if not scalar else None
    digits = _validated_input_digits(source_codes, origin)
    _validated_dest_digit(destination, dest_digit)
    dictionary = _build_dictionary(origin, destination)
    origin_col = f"{_prefix(origin)}_{digits}d"
    destination_col = f"{_prefix(destination)}_{dest_digit}d"
    if origin_col not in dictionary.columns:
        raise ValueError("Origin code not supported.")
    if destination_col not in dictionary.columns:
        raise ValueError("Destination code not supported.")
    matches_df = _prepare_matches(
        source_codes, dictionary, origin_col, destination_col, origin
    )
    matches_df, bec_trimmed = _trim_bec_matches_if_needed(
        matches_df, destination, dest_digit
    )
    if bec_trimmed:
        warnings.warn(
            "Some matches are not available at the requested BEC4 detail. Returned the finest available BEC4 codes instead.",
            stacklevel=2,
        )
    return _format_concord_output(source_codes, matches_df, origin, scalar, all_matches)


def concord_hs(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_sitc(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_naics(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_isic(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_hs_naics(sourcevar, origin, destination, dest_digit=6, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_hs_sitc(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_hs_isic(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_sitc_naics(sourcevar, origin, destination, dest_digit=6, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_sitc_isic(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_naics_isic(sourcevar, origin, destination, dest_digit=4, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_hs_bec(sourcevar, origin, destination, dest_digit=2, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_sitc_bec(sourcevar, origin, destination, dest_digit=2, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_naics_bec(sourcevar, origin, destination, dest_digit=2, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def concord_isic_bec(sourcevar, origin, destination, dest_digit=2, all_matches=False):
    return concord(
        sourcevar, origin, destination, dest_digit=dest_digit, all_matches=all_matches
    )


def get_desc(sourcevar, origin):
    origin = origin.upper()
    source_codes, scalar = _normalize_codes(sourcevar)
    if not source_codes:
        return [] if not scalar else None
    desc_df = _load_desc_dataset(origin, DESC_DATASETS)
    _validated_input_digits(source_codes, origin)
    _warn_missing_codes(source_codes, desc_df["code"], origin)
    mapping = (
        desc_df.drop_duplicates(subset=["code"]).set_index("code")["desc"].to_dict()
    )
    out = [None if code is None else mapping.get(code) for code in source_codes]
    return _restore_scalar(out, scalar)


def get_product(pattern, origin, digits=4, type="regex", ignore_case=True):
    origin = origin.upper()
    if origin == "BEC4" and digits > 3:
        digits = 2
        warnings.warn(
            "BEC4 codes only accept 1, 2, 3-digit. 'digits' was reset to 2.",
            stacklevel=2,
        )
    if digits not in _info(origin)["digits"]:
        raise ValueError(_dest_digit_message(origin))
    desc_df = _load_desc_dataset(origin, PRODUCT_DESC_DATASETS)
    if type == "regex":
        mask = desc_df["desc"].str.contains(
            pattern, case=not ignore_case, regex=True, na=False
        )
    elif type in {"fixed", "coll"}:
        mask = desc_df["desc"].str.contains(
            re.escape(pattern), case=not ignore_case, regex=True, na=False
        )
    else:
        raise ValueError("Interpretation type not supported.")
    out = desc_df.loc[mask & desc_df["code"].str.len().eq(digits), "code"].tolist()
    if _family(origin) == "NAICS" and digits == 2:
        out_aug = desc_df.loc[
            mask & desc_df["code"].isin(EXEMPT_NAICS), "code"
        ].tolist()
        out = out + out_aug
    out = _unique_preserve_order(out)
    if not out:
        warnings.warn("No matches found and returned NA.", stacklevel=2)
        return None
    return out


def get_intermediate(sourcevar, origin):
    origin = origin.upper()
    source_codes, scalar = _normalize_codes(sourcevar)
    desc_df = _load_desc_dataset(origin, INTERMEDIATE_DESC_DATASETS)
    allowed_digits = [6, 4, 2] if _family(origin) == "NAICS" else None
    digits = _validated_input_digits(
        source_codes, origin, allowed_digits=allowed_digits
    )
    keywords = [r" part", r"^part", r"intermediate", r"component"]
    exclude = [r"party", r"particles", r"partition", r"edible parts"]
    max_digit = int(desc_df["code"].str.len().max())
    detailed = desc_df.copy()
    detailed["intermediate"] = (
        detailed["desc"].str.contains(
            "|".join(keywords), case=False, regex=True, na=False
        )
        & ~detailed["desc"].str.contains(
            "|".join(exclude), case=False, regex=True, na=False
        )
    ).astype(int)
    detailed = detailed.loc[detailed["code"].str.len().eq(max_digit)].copy()
    detailed["code_target"] = detailed["code"].str[:digits]
    grouped = (
        detailed.groupby("code_target", dropna=False)
        .agg(
            n_intermediate=("intermediate", "sum"),
            n_target_group=("code_target", "size"),
        )
        .reset_index()
    )
    grouped["proportion"] = grouped["n_intermediate"] / grouped["n_target_group"]
    if _family(origin) == "NAICS":
        grouped["code_target"] = grouped["code_target"].replace(
            {
                "31": "31-33",
                "32": "31-33",
                "33": "31-33",
                "44": "44-45",
                "45": "44-45",
                "48": "48-49",
                "49": "48-49",
            }
        )
        grouped = (
            grouped.groupby("code_target", dropna=False)
            .agg(
                n_intermediate=("n_intermediate", "sum"),
                n_target_group=("n_target_group", "sum"),
            )
            .reset_index()
        )
        grouped["proportion"] = grouped["n_intermediate"] / grouped["n_target_group"]
    _warn_missing_codes(source_codes, grouped["code_target"], origin)
    mapping = grouped.set_index("code_target")["proportion"].to_dict()
    out = [
        float("nan") if code is None or code not in mapping else float(mapping[code])
        for code in source_codes
    ]
    return _restore_scalar(out, scalar)


def get_proddiff(sourcevar, origin, setting="CON", prop=""):
    origin = origin.upper()
    setting = setting.upper()
    source_codes, scalar = _normalize_codes(sourcevar)
    rauch_df = _load_dataset("sitc2_rauch")
    if setting not in {"CON", "LIB"}:
        raise ValueError("Setting not supported.")
    if origin == "SITC2":
        digits = _validated_input_digits(source_codes, origin)
        if digits > 4:
            sitc_codes = [None if code is None else code[:4] for code in source_codes]
        elif digits < 4:
            sitc_codes = [
                None if code is None else code.ljust(4, "0") for code in source_codes
            ]
        else:
            sitc_codes = source_codes
        via_matches = [
            {"match": [code], "weight": [1.0]}
            if code is not None
            else {"match": [None], "weight": [None]}
            for code in sitc_codes
        ]
    else:
        via_matches = concord(
            source_codes, origin, "SITC2", dest_digit=4, all_matches=True
        )
        if isinstance(via_matches, dict):
            via_matches = [via_matches]
    rauch_map = rauch_df.set_index("SITC2")[setting].to_dict()
    type_list = []
    missing_codes = []
    for code, result in zip(source_codes, via_matches):
        matches = result["match"]
        values = [rauch_map.get(match) for match in matches if match is not None]
        values = [value for value in values if value is not None]
        if not values:
            missing_codes.append(code)
        type_list.append(values)
    if missing_codes:
        cleaned = [code for code in missing_codes if code is not None]
        if cleaned:
            warnings.warn(
                f"No Rauch classification exists for {origin} code(s): {', '.join(cleaned)}. Returned NA.",
                stacklevel=2,
            )
    summaries = []
    for values in type_list:
        counts = {
            key: sum(1 for value in values if value == key) for key in ["w", "r", "n"]
        }
        total = sum(counts.values())
        proportions = {
            key: (counts[key] / total if total else float("nan")) for key in counts
        }
        summaries.append(
            pd.DataFrame(
                {
                    "rauch": ["w", "r", "n"],
                    "freq": [counts["w"], counts["r"], counts["n"]],
                    "proportion": [
                        proportions["w"],
                        proportions["r"],
                        proportions["n"],
                    ],
                }
            )
        )
    prop_key = prop.lower()
    if prop_key in {"w", "r", "n"}:
        out = []
        for summary in summaries:
            value = summary.loc[summary["rauch"] == prop_key, "proportion"].iloc[0]
            out.append(float(value) if not pd.isna(value) else float("nan"))
        return _restore_scalar(out, scalar)
    return _restore_scalar(summaries, scalar)


def _expand_match_results(source_codes, results):
    rows = []
    for index, (source_code, result) in enumerate(zip(source_codes, results), start=1):
        for match, weight in zip(result["match"], result["weight"]):
            rows.append(
                {"index": index, "input": source_code, "match": match, "weight": weight}
            )
    return pd.DataFrame(rows)


def get_sigma(sourcevar, origin, country="USA", use_sitc=False, give_avg=True):
    origin = origin.upper()
    country = country.upper()
    source_codes, scalar = _normalize_codes(sourcevar)
    if any(code is None for code in source_codes):
        raise ValueError("'sourcevar' has codes with NA. Please remove NAs.")
    digits = _validated_input_digits(source_codes, origin)
    if not use_sitc:
        dictionary = _load_dataset("sigma_hs0")
        if country not in set(dictionary["iso3c"].astype(str).tolist()):
            raise ValueError("No data for specified country.")
        dictionary = dictionary.loc[dictionary["iso3c"] == country].copy()
        if origin == "HS0":
            if digits == 3:
                codes_3d = source_codes
                if give_avg:
                    mapping = (
                        dictionary.drop_duplicates(subset=["HS0_3d"])
                        .set_index("HS0_3d")["sigma"]
                        .to_dict()
                    )
                    out = [float(mapping.get(code, float("nan"))) for code in codes_3d]
                    return _restore_scalar(out, scalar)
                out = [
                    {
                        "elasticity": dictionary.loc[
                            dictionary["HS0_3d"] == code, "sigma"
                        ].tolist()
                    }
                    for code in codes_3d
                ]
                return _restore_scalar(out, scalar)
            if digits > 3:
                codes_3d = [code[:3] for code in source_codes]
                if give_avg:
                    mapping = (
                        dictionary.drop_duplicates(subset=["HS0_3d"])
                        .set_index("HS0_3d")["sigma"]
                        .to_dict()
                    )
                    out = [float(mapping.get(code, float("nan"))) for code in codes_3d]
                    return _restore_scalar(out, scalar)
                out = [
                    {
                        "elasticity": dictionary.loc[
                            dictionary["HS0_3d"] == code, "sigma"
                        ].tolist()
                    }
                    for code in codes_3d
                ]
                return _restore_scalar(out, scalar)
            if digits == 2:
                if give_avg:
                    grouped = (
                        dictionary.groupby("HS0_2d", dropna=False)["sigma"]
                        .mean()
                        .to_dict()
                    )
                    out = [
                        float(grouped.get(code, float("nan"))) for code in source_codes
                    ]
                    return _restore_scalar(out, scalar)
                out = [
                    {
                        "elasticity": dictionary.loc[
                            dictionary["HS0_2d"] == code, "sigma"
                        ].tolist()
                    }
                    for code in source_codes
                ]
                return _restore_scalar(out, scalar)
            raise ValueError("Please supply at least 2-digits for HS codes.")
        converted = concord(source_codes, origin, "HS0", dest_digit=4, all_matches=True)
        if isinstance(converted, dict):
            converted = [converted]
        if give_avg:
            out = []
            for result in converted:
                hs3 = _unique_preserve_order(
                    [match[:3] for match in result["match"] if match is not None]
                )
                values = (
                    dictionary.loc[dictionary["HS0_3d"].isin(hs3), "sigma"]
                    .dropna()
                    .drop_duplicates()
                    .tolist()
                )
                out.append(float(sum(values) / len(values)) if values else float("nan"))
            return _restore_scalar(out, scalar)
        out = []
        for result in converted:
            hs3 = _unique_preserve_order(
                [match[:3] for match in result["match"] if match is not None]
            )
            values = (
                dictionary.loc[dictionary["HS0_3d"].isin(hs3), "sigma"]
                .dropna()
                .drop_duplicates()
                .tolist()
            )
            out.append({"elasticity": values or [float("nan")]})
        return _restore_scalar(out, scalar)
    dictionary = _load_dataset("sigma_sitc3")
    if country != "USA":
        raise ValueError("Only 'country = USA' is allowed when use_sitc is True.")
    if origin == "SITC3":
        if digits > 5:
            raise ValueError("Only 1 to 5-digit SITC codes are allowed.")
        column = f"SITC3_{digits}d"
        if give_avg:
            out = []
            for code in source_codes:
                values = (
                    dictionary.loc[dictionary[column] == code, "sigma"]
                    .dropna()
                    .tolist()
                )
                out.append(float(sum(values) / len(values)) if values else float("nan"))
            return _restore_scalar(out, scalar)
        out = []
        for code in source_codes:
            values = (
                dictionary.loc[dictionary[column] == code, "sigma"].dropna().tolist()
            )
            out.append({"elasticity": values or [float("nan")]})
        return _restore_scalar(out, scalar)
    converted = concord(source_codes, origin, "SITC3", dest_digit=5, all_matches=True)
    if isinstance(converted, dict):
        converted = [converted]
    if give_avg:
        out = []
        for result in converted:
            matches = _unique_preserve_order(
                [match for match in result["match"] if match is not None]
            )
            values = (
                dictionary.loc[dictionary["SITC3_5d"].isin(matches), "sigma"]
                .dropna()
                .drop_duplicates()
                .tolist()
            )
            out.append(float(sum(values) / len(values)) if values else float("nan"))
        return _restore_scalar(out, scalar)
    out = []
    for result in converted:
        matches = _unique_preserve_order(
            [match for match in result["match"] if match is not None]
        )
        values = (
            dictionary.loc[dictionary["SITC3_5d"].isin(matches), "sigma"]
            .dropna()
            .drop_duplicates()
            .tolist()
        )
        out.append({"elasticity": values or [float("nan")]})
    return _restore_scalar(out, scalar)


def get_upstream(sourcevar, origin, country, year, setting="GVC_Ui", detailed=False):
    origin = origin.upper()
    country = country.upper()
    year = str(year)
    source_codes, scalar = _normalize_codes(sourcevar)
    digits = _validated_input_digits(source_codes, origin)
    upstream = _load_dataset("upstream")
    wiod = (
        _load_dataset("wiod_2013")[["ISIC3_2d", "WIOT2013_n"]].drop_duplicates().copy()
    )
    if country not in set(upstream["ISO3C"].astype(str).tolist()):
        raise ValueError("The input 'country' is not supported.")
    if setting not in {"GVC_Ui", "GVC_FUGOi", "GVC_Di", "GVC_VAGOi"}:
        raise ValueError("The input 'setting' is not supported.")
    if not detailed:
        if year not in {str(value) for value in range(1995, 2012)}:
            raise ValueError(
                "The input 'year' is not supported. Please ensure that the 'year' is between 1995 and 2011."
            )
        upstream_sub = upstream.loc[
            (upstream["YEAR"] == year) & (upstream["ISO3C"] == country),
            ["YEAR", "ISO3C", "WIOT2013_n", setting],
        ].copy()
        if origin == "ISIC3":
            if digits == 2:
                source_post = source_codes
            elif digits > 2:
                source_post = [
                    None if code is None else code[:2] for code in source_codes
                ]
            else:
                raise ValueError("Please input at least two digits for ISIC3 codes.")
            missing = [
                code
                for code in source_post
                if code is not None and code not in set(wiod["ISIC3_2d"].tolist())
            ]
            if missing:
                warnings.warn(
                    f"No upstream/downstream estimate available for matched 2-digit ISIC3 code(s): {', '.join(_unique_preserve_order(missing))}.",
                    stacklevel=2,
                )
            wiot_map = (
                wiod.drop_duplicates(subset=["ISIC3_2d"])
                .set_index("ISIC3_2d")["WIOT2013_n"]
                .to_dict()
            )
            value_map = (
                upstream_sub.drop_duplicates(subset=["WIOT2013_n"])
                .set_index("WIOT2013_n")[setting]
                .to_dict()
            )
            out = []
            for code in source_post:
                wiot_code = wiot_map.get(code)
                value = value_map.get(wiot_code, float("nan"))
                out.append(float(value) if not pd.isna(value) else float("nan"))
            return _restore_scalar(out, scalar)
        converted = concord(
            source_codes, origin, "ISIC3", dest_digit=2, all_matches=True
        )
        if isinstance(converted, dict):
            converted = [converted]
        expanded = _expand_match_results(source_codes, converted)
        expanded = expanded.rename(columns={"match": "ISIC3_2d"})
        merged = expanded.merge(wiod, on="ISIC3_2d", how="left")
        merged = merged.merge(
            upstream_sub.rename(columns={setting: "estimate"}),
            on="WIOT2013_n",
            how="left",
        )
        out = []
        for index in range(1, len(source_codes) + 1):
            subset = merged.loc[merged["index"] == index].copy()
            subset["weight_temp"] = subset["weight"].fillna(0) * subset[
                "ISIC3_2d"
            ].notna().astype(float)
            weight_sum = subset["weight_temp"].sum()
            if weight_sum == 0:
                out.append(float("nan"))
            else:
                subset["weight_norm"] = subset["weight_temp"] / weight_sum
                out.append(
                    float((subset["weight_norm"] * subset["estimate"].fillna(0)).sum())
                )
        return _restore_scalar(out, scalar)
    if year not in {"2002", "2007", "2012"}:
        raise ValueError(
            "The input 'year' is not supported by detailed measurements. Please make sure that the 'year' is either 2002, 2007, or 2012."
        )
    if country != "USA":
        raise ValueError("Detailed upstream measures only exist for USA.")
    if setting != "GVC_Ui":
        raise ValueError("Detailed upstream measures only exist for GVC_Ui.")
    upstream_detail = _load_dataset("upstream_us_detailed")
    upstream_detail = upstream_detail.loc[upstream_detail["YEAR"] == year].copy()
    if year == "2002":
        bea_naics = (
            _load_dataset("bea2002_naics2002")
            .copy()
            .rename(
                columns={
                    "BEA2002": "BEA",
                    "NAICS2002_6d": "NAICS_6d",
                    "NAICS2002_5d": "NAICS_5d",
                    "NAICS2002_4d": "NAICS_4d",
                    "NAICS2002_3d": "NAICS_3d",
                    "NAICS2002_2d": "NAICS_2d",
                }
            )
        )
        target_class = "NAICS2002"
    elif year == "2007":
        bea_naics = (
            _load_dataset("bea2007_naics2007")
            .copy()
            .rename(
                columns={
                    "BEA2007": "BEA",
                    "NAICS2007_6d": "NAICS_6d",
                    "NAICS2007_5d": "NAICS_5d",
                    "NAICS2007_4d": "NAICS_4d",
                    "NAICS2007_3d": "NAICS_3d",
                    "NAICS2007_2d": "NAICS_2d",
                }
            )
        )
        target_class = "NAICS2007"
    else:
        bea_naics = (
            _load_dataset("bea2012_naics2012")
            .copy()
            .rename(
                columns={
                    "BEA2012": "BEA",
                    "NAICS2012_6d": "NAICS_6d",
                    "NAICS2012_5d": "NAICS_5d",
                    "NAICS2012_4d": "NAICS_4d",
                    "NAICS2012_3d": "NAICS_3d",
                    "NAICS2012_2d": "NAICS_2d",
                }
            )
        )
        target_class = "NAICS2012"
    if _family(origin) == "NAICS":
        all_origin_codes = pd.concat(
            [
                bea_naics[column]
                for column in [
                    "NAICS_6d",
                    "NAICS_5d",
                    "NAICS_4d",
                    "NAICS_3d",
                    "NAICS_2d",
                ]
            ],
            ignore_index=True,
        )
        _warn_missing_codes(source_codes, all_origin_codes, origin)
        input_df = pd.DataFrame(
            {"input": source_codes, "index": range(1, len(source_codes) + 1)}
        )
        input_df = input_df.rename(columns={"input": f"NAICS_{digits}d"})
        merged = input_df.merge(bea_naics, on=f"NAICS_{digits}d", how="left")
        merged = merged.merge(
            upstream_detail[["CODE", "GVC_Ui"]].rename(columns={"CODE": "BEA"}),
            on="BEA",
            how="left",
        )
        out = merged.groupby("index", dropna=False)["GVC_Ui"].mean().tolist()
        out = [float(value) if not pd.isna(value) else float("nan") for value in out]
        return _restore_scalar(out, scalar)
    converted = concord(
        source_codes, origin, target_class, dest_digit=6, all_matches=True
    )
    if isinstance(converted, dict):
        converted = [converted]
    expanded = _expand_match_results(source_codes, converted).rename(
        columns={"match": "NAICS_6d"}
    )
    merged = expanded.merge(bea_naics, on="NAICS_6d", how="left")
    merged = merged.merge(
        upstream_detail[["CODE", "GVC_Ui"]].rename(columns={"CODE": "BEA"}),
        on="BEA",
        how="left",
    )
    out = []
    for index in range(1, len(source_codes) + 1):
        subset = merged.loc[merged["index"] == index].copy()
        subset["weight_temp"] = subset["weight"].fillna(0) * subset[
            "BEA"
        ].notna().astype(float)
        weight_sum = subset["weight_temp"].sum()
        if weight_sum == 0:
            out.append(float("nan"))
        else:
            subset["weight_norm"] = subset["weight_temp"] / weight_sum
            out.append(
                float((subset["weight_norm"] * subset["GVC_Ui"].fillna(0)).sum())
            )
    return _restore_scalar(out, scalar)
