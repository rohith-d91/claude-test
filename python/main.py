import contextlib
import sys

import snowflake.connector
from pprint import pprint


@contextlib.contextmanager
def get_snowflake_connection():
    """Yield a Snowflake connection (SSO via browser)."""
    conn = snowflake.connector.connect(
        account="chime",
        user="rohith.devarasetty@chime.com",
        authenticator="externalbrowser",
        role="SNOWFLAKE_PROD_ANALYST_OKTA",
        warehouse="ANALYTICS_WH",
        client_session_keep_alive=True,
        login_timeout=3600,
    )
    try:
        yield conn
    finally:
        conn.close()


def main() -> None:
    # Show something immediately; browser SSO can sit here a long time with no other output
    print("Starting… (a browser window may open for login)", file=sys.stdout, flush=True)
    with get_snowflake_connection() as conn:
        print("Connected to Snowflake.", file=sys.stdout, flush=True)
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM EDW_DB.MARKETING.FACT_MARKETING_USER_SPEND LIMIT 10"
            )
            rows = cur.fetchall()

    n = len(rows)
    print(f"Done. Rows returned: {n}\n", file=sys.stdout, flush=True)
    pprint(rows, stream=sys.stdout, width=120)
    # Extra plain print so a tiny result set is still obvious
    if n and rows:
        print(f"First row sample (first 5 values): {rows[0][:5]!r}", flush=True)


if __name__ == "__main__":
    main()
