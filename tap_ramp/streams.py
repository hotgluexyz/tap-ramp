"""Stream type classes for tap-ramp."""

import os
from pathlib import Path
from typing import Iterable, Optional

import requests
from hotglue_singer_sdk import typing as th

from tap_ramp.client import RampStream


class BillsStream(RampStream):
    """Bills stream - list of bills from Ramp API."""

    name = "bills"
    path = "/developer/v1/bills"

    def get_child_context(self, record: dict, context: Optional[dict] = None) -> dict:
        """Provide bill context for child streams."""
        return {"bill_id": record["id"], "invoice_urls": record.get("invoice_urls") or []}

    schema = th.PropertiesList(
        th.Property("id", th.StringType),
        th.Property("remote_id", th.StringType),
        th.Property("invoice_number", th.StringType),
        th.Property("memo", th.StringType),
        th.Property("vendor_memo", th.StringType),
        th.Property("status", th.StringType),
        th.Property("status_summary", th.StringType),
        th.Property("approval_status", th.StringType),
        th.Property("sync_status", th.StringType),
        th.Property("enable_accounting_sync", th.BooleanType),
        th.Property("fx_conversion_rate", th.StringType),
        th.Property("deep_link_url", th.StringType),
        th.Property("entity_id", th.StringType),
        th.Property("vendor_contact_id", th.StringType),
        th.Property("purchase_order_id", th.StringType),
        th.Property("created_at", th.DateTimeType),
        th.Property("issued_at", th.DateTimeType),
        th.Property("due_at", th.DateTimeType),
        th.Property("paid_at", th.DateTimeType),
        th.Property("archived_at", th.DateTimeType),
        th.Property("draft_bill_created_at", th.DateTimeType),
        th.Property("accounting_date", th.DateTimeType),
        th.Property("posting_date", th.DateTimeType),
        th.Property(
            "amount",
            th.ObjectType(
                th.Property("amount", th.IntegerType),
                th.Property("currency_code", th.StringType),
                th.Property("minor_unit_conversion_rate", th.IntegerType),
            ),
        ),
        th.Property(
            "vendor",
            th.ObjectType(
                th.Property("id", th.StringType),
                th.Property("name", th.StringType),
                th.Property("type", th.StringType),
                th.Property("remote_id", th.StringType),
                th.Property("remote_name", th.StringType),
                th.Property("remote_code", th.StringType),
            ),
        ),
        th.Property(
            "bill_owner",
            th.ObjectType(
                th.Property("id", th.StringType),
                th.Property("first_name", th.StringType),
                th.Property("last_name", th.StringType),
            ),
        ),
        th.Property(
            "payment",
            th.ObjectType(
                th.Property("id", th.StringType),
                th.Property("payment_method", th.StringType),
                th.Property("payment_date", th.StringType),
                th.Property("effective_date", th.StringType),
                th.Property(
                    "trace_id",
                    th.ObjectType(
                        th.Property("descriptor", th.StringType),
                        th.Property("trace_id", th.StringType),
                    ),
                ),
                th.Property(
                    "amount",
                    th.ObjectType(
                        th.Property("amount", th.IntegerType),
                        th.Property("currency_code", th.StringType),
                        th.Property("minor_unit_conversion_rate", th.IntegerType),
                    ),
                ),
                th.Property(
                    "details",
                    th.ObjectType(
                        th.Property("schema_type", th.StringType),
                        th.Property("is_same_day", th.BooleanType),
                        th.Property("approval_status", th.StringType),
                        th.Property("source_bank_account_id", th.StringType),
                        th.Property("vendor_account_id", th.StringType),
                    ),
                ),
            ),
        ),
        th.Property(
            "line_items",
            th.ArrayType(
                th.ObjectType(
                    th.Property("memo", th.StringType),
                    th.Property("purchase_order_line_item_id", th.StringType),
                    th.Property("item_receipt_line_item_ids", th.ArrayType(th.StringType)),
                    th.Property(
                        "amount",
                        th.ObjectType(
                            th.Property("amount", th.IntegerType),
                            th.Property("currency_code", th.StringType),
                            th.Property("minor_unit_conversion_rate", th.IntegerType),
                        ),
                    ),
                    th.Property(
                        "accounting_field_selections",
                        th.ArrayType(
                            th.ObjectType(
                                th.Property("id", th.StringType),
                                th.Property("name", th.StringType),
                                th.Property("external_id", th.StringType),
                                th.Property("external_code", th.StringType),
                                th.Property("provider_name", th.StringType),
                                th.Property(
                                    "category_info",
                                    th.ObjectType(
                                        th.Property("id", th.StringType),
                                        th.Property("name", th.StringType),
                                        th.Property("type", th.StringType),
                                        th.Property("external_id", th.StringType),
                                    ),
                                ),
                            )
                        ),
                    ),
                )
            ),
        ),
        th.Property("invoice_urls", th.ArrayType(th.StringType)),
        th.Property("purchase_order_ids", th.ArrayType(th.StringType)),
        th.Property("item_receipt_ids", th.ArrayType(th.StringType)),
        th.Property(
            "applied_vendor_credits",
            th.ArrayType(
                th.ObjectType(
                    th.Property("id", th.StringType),
                    th.Property(
                        "amount",
                        th.ObjectType(
                            th.Property("amount", th.IntegerType),
                            th.Property("currency_code", th.StringType),
                            th.Property("minor_unit_conversion_rate", th.IntegerType),
                        ),
                    ),
                )
            ),
        ),
        th.Property(
            "inventory_line_items",
            th.ArrayType(
                th.ObjectType(
                    th.Property("memo", th.StringType),
                    th.Property("purchase_order_line_item_id", th.StringType),
                    th.Property("item_receipt_line_item_ids", th.ArrayType(th.StringType)),
                    th.Property("quantity", th.NumberType),
                    th.Property(
                        "amount",
                        th.ObjectType(
                            th.Property("amount", th.IntegerType),
                            th.Property("currency_code", th.StringType),
                            th.Property("minor_unit_conversion_rate", th.IntegerType),
                        ),
                    ),
                    th.Property(
                        "unit_price",
                        th.ObjectType(
                            th.Property("amount", th.IntegerType),
                            th.Property("currency_code", th.StringType),
                            th.Property("minor_unit_conversion_rate", th.IntegerType),
                        ),
                    ),
                    th.Property(
                        "accounting_field_selections",
                        th.ArrayType(
                            th.ObjectType(
                                th.Property("id", th.StringType),
                                th.Property("name", th.StringType),
                                th.Property("external_id", th.StringType),
                                th.Property("external_code", th.StringType),
                                th.Property("provider_name", th.StringType),
                                th.Property(
                                    "category_info",
                                    th.ObjectType(
                                        th.Property("id", th.StringType),
                                        th.Property("name", th.StringType),
                                        th.Property("type", th.StringType),
                                        th.Property("external_id", th.StringType),
                                    ),
                                ),
                            )
                        ),
                    ),
                )
            ),
        ),
        th.Property(
            "accounting_field_selections",
            th.ArrayType(
                th.ObjectType(
                    th.Property("id", th.StringType),
                    th.Property("name", th.StringType),
                    th.Property("external_id", th.StringType),
                    th.Property("external_code", th.StringType),
                    th.Property("provider_name", th.StringType),
                    th.Property(
                        "category_info",
                        th.ObjectType(
                            th.Property("id", th.StringType),
                            th.Property("name", th.StringType),
                            th.Property("type", th.StringType),
                            th.Property("external_id", th.StringType),
                        ),
                    ),
                )
            ),
        ),
    ).to_dict()


class AttachmentsStream(RampStream):
    """Attachments stream - downloads invoice PDFs from URLs passed through parent context.

    invoice_urls are passed through context from the parent stream.
    """

    name = "attachments"
    parent_stream_type = BillsStream
    primary_keys = ["bill_id", "file_name"]
    replication_key = None

    schema = th.PropertiesList(
        th.Property("bill_id", th.StringType),
        th.Property("url", th.StringType),
        th.Property("file_name", th.StringType),
        th.Property("file_path", th.StringType),
        th.Property("download_status", th.StringType),
        th.Property("error_message", th.StringType),
    ).to_dict()

    def get_context_state(self, context: Optional[dict]) -> dict:
        """Return the flat stream-level state so no per-bill partitions are written to state."""
        return self.stream_state

    def _output_folder(self, bill_id: str) -> Path:
        """Return (and create) the output folder for a bill's attachments."""
        job_id = os.environ.get("JOB_ID")
        base = Path(f"/home/hotglue/{job_id}/sync-output") if job_id else Path(".")
        folder = base / "attachments" / bill_id
        folder.mkdir(parents=True, exist_ok=True)
        return folder

    def _filename_from_url(self, url: str, bill_id: str) -> str:
        """Extract filename from the pre-signed URL path before the query string."""
        try:
            segment = url.split("?")[0].rstrip("/").split("/")[-1]
            if segment:
                return segment
        except Exception:
            pass
        return f"{bill_id}.pdf"

    def _download_file(self, bill_id: str, url: str) -> dict:
        """Download a single attachment and return a record with metadata."""
        file_name = self._filename_from_url(url, bill_id)
        try:
            file_path = self._output_folder(bill_id) / file_name
            response = requests.get(url, timeout=30)
            if response.status_code == 404:
                return {
                    "bill_id": bill_id,
                    "url": url,
                    "file_name": file_name,
                    "file_path": None,
                    "download_status": "not_found",
                    "error_message": None,
                }
            if response.status_code >= 400:
                error_msg = f"HTTP {response.status_code}: {response.text[:200]}"
                self.logger.warning("Failed to download attachment for bill %s: %s", bill_id, error_msg)
                return {
                    "bill_id": bill_id,
                    "url": url,
                    "file_name": file_name,
                    "file_path": None,
                    "download_status": "error",
                    "error_message": error_msg,
                }
            with open(file_path, "wb") as f:
                f.write(response.content)
            self.logger.info("Downloaded attachment for bill %s → %s", bill_id, file_path)
            return {
                "bill_id": bill_id,
                "url": url,
                "file_name": file_name,
                "file_path": str(file_path),
                "download_status": "success",
                "error_message": None,
            }
        except Exception as ex:
            self.logger.error("Error downloading attachment for bill %s: %s", bill_id, ex)
            return {
                "bill_id": bill_id,
                "url": url,
                "file_name": file_name,
                "file_path": None,
                "download_status": "error",
                "error_message": str(ex),
            }

    def get_records(self, context: Optional[dict]) -> Iterable[dict]:
        """Download each invoice URL from the parent context — no extra API call."""
        bill_id = context["bill_id"]
        for url in context.get("invoice_urls") or []:
            yield self._download_file(bill_id, url)
