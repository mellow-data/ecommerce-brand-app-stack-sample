<p align="center">
  <img src="https://mellowdata.net/logo.png" alt="Mellow Data logo" width="72" height="72">
</p>

# Shopify & WooCommerce Store Leads & App-Stack Sample Dataset

Sample of corporate Shopify and WooCommerce storefronts with detected SaaS app stacks (Klaviyo, Gorgias, Recharge, Triple Whale), business-model classification (OWN_BRAND_DTC, B2B_WHOLESALE, DROPSHIPPER), and legal-entity designators.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live Mellow Data database (**30,330 records**; query `GET https://api.mellowdata.net/v1/health` for exact live counts).

**Direct REST API & Remote MCP (Mellow Data):** [https://mellowdata.net](https://mellowdata.net) (`https://api.mellowdata.net/v1/brands` | `https://api.mellowdata.net/mcp`)

**Apify Store Actor:** [https://apify.com/mellowbot/corporate-ecommerce-brand-database](https://apify.com/mellowbot/corporate-ecommerce-brand-database) ($1 / 1,000 records)

## Common Use Cases

- Filter Shopify or WooCommerce brands by installed marketing or subscription apps
- Separate direct-to-consumer brands from B2B wholesale storefronts and dropshippers
- Enrich outbound account lists with corporate legal entity names and country hints

## Schema (16 columns in sample)

`domain`, `brand_name`, `platform`, `business_model`, `sub_niche`, `confidence`, `app_stack_json`, `app_count`, `currency`, `country_hint`, `verified_corporate`, `legal_entity_name`, `legal_entity_type`, `has_b2b_signals`, `has_dropship_signals`, `crawl_id`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| domain | brand_name | platform | business_model | sub_niche | confidence |
| --- | --- | --- | --- | --- | --- |
| coaxshop.hu | Coaxshop | woocommerce | OWN_BRAND_DTC | Electronics & Gadgets | 0.9 |
| caminettigrazioli.it | Caminetti Grazioli | woocommerce | OWN_BRAND_DTC | Home & Living | 0.9 |
| kiddospace.de | KiddoSpace | shopify | OWN_BRAND_DTC | Baby & Kids | 0.9 |
| apparis.com | Apparis | shopify | OWN_BRAND_DTC | Apparel & Footwear | 0.98 |
| hurom.com | Hurom | shopify | OWN_BRAND_DTC | Electronics & Gadgets | 0.99 |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/corporate-ecommerce-brand-database` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://mrTHhreuuBNgcAaIQ.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"platforms": ["shopify"], "verifiedCorporateOnly": true, "maxItems": 25}'
```

### Streamable HTTP MCP Tool Call (`query_ecommerce_brands`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "query_ecommerce_brands",
    "arguments": {
  "platforms": [
    "shopify"
  ],
  "verifiedCorporateOnly": true,
  "maxItems": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/corporate-ecommerce-brand-database
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/corporate-ecommerce-brand-database.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/corporate-ecommerce-brand-database
- Mellow Data Portal & Direct API Keys: https://mellowdata.net
- Direct Edge REST Endpoint: `https://api.mellowdata.net/v1/brands` (health: `https://api.mellowdata.net/v1/health`)
- Direct Remote MCP Endpoint: `https://api.mellowdata.net/mcp`
- Support: `hello@mellowdata.net`
