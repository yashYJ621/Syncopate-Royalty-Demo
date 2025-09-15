from dataclasses import dataclass

@dataclass(frozen=True)
class CanonicalRow:
    statement_id: str
    source: str            # e.g., 'DSP_X', 'PRO_Y'
    report_period_start: str
    report_period_end: str
    work_title: str
    recording_title: str
    artist_name: str
    isrc: str | None
    iswc: str | None
    territory: str         # ISO country code or region label
    channel: str           # streaming, radio, sync, live, merch, etc.
    units: float | None
    amount: float
    currency: str
