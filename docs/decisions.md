# Decision log

| Date | Decision | Rejected | Why |
| --- | --- | --- | --- |
| 2026-12-16 | Keep `fact_position` and `fact_fund_holding` separate and combine them in gold | One table for all holdings | Source, grain and reliability differ; one table risks double counting |
| 2026-12-16 | Split catalogs by environment, with a schema per layer | One catalog per layer | The same code can be tested in dev and then deployed to prod |
