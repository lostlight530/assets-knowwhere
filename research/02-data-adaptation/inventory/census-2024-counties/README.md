# County reference inventory · 2024 / 县级地理参考原始库存

**Source:** U.S. Census Bureau, *2024 Gazetteer Files, National Counties*, [fixed-vintage publication](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.2024.html) and [record layout](https://www.census.gov/programs-surveys/geography/technical-documentation/records-layout/gaz-record-layouts/gaz24-record-layouts.html). See [provenance](provenance.json) for the official archive, original byte digests, retrieval date, selection rule and retained sample digest

This first independent, retained input contains 128 published county-level geographic facts. The historical 128 Model Atlas documents are a sizing reference only, not 128 existing inventory rows. The Census Bureau is credited as the source under its [public-use citation guidance](https://www.census.gov/about/policies/citation.html). This repository's software license is not a license grant for Census materials. No trademark, logo, maps, microdata or assertion of Census endorsement is included

本批为 02 独立保存的首批 128 条公开地理参考记录，Atlas 历史 128 个生成卡只用于定规模，并非本仓前 128 条库存。不复制原 ZIP、不引用第三方正文、不暗示官方认可；软件许可不替来源数据授予许可

## Selection and transformation / 选样与转化

- Population: 3,222 county or county-equivalent records as delivered in this exact national file. Sort by SHA-256 of the ASCII five-character GEOID, tie-break by GEOID, take 128 and present the subset in GEOID order. This deterministic subset covers 40 source jurisdictions and includes nine GEOIDs with leading zeroes; it is not a representative survey
- The [retained TSV](counties-128.tsv) keeps the ten source field values, removing right-side ASCII padding and writing UTF-8/LF. Treat GEOID as text, areas as source measurements for statistical use, and the provided point as a representative point, not a legal boundary
- 研究时可核对同名不同 GEOID、前导零、分母及面积单位，不能拿本批解释总体分布、人口或趋势。不把地址与个人联系起来，也不推断精确边界
- Use the local [replayer](replay.py) to verify the retained bytes, or pass the downloaded official ZIP explicitly to reproduce the sample. The script can emit 128 derived knowledge records without ingestion. This is not a Model Atlas conversion and adds no new input support to that adapter

```sh
python research/02-data-adaptation/inventory/census-2024-counties/replay.py
python research/02-data-adaptation/inventory/census-2024-counties/replay.py --source-zip /path/to/2024_Gaz_counties_national.zip
python research/02-data-adaptation/inventory/census-2024-counties/replay.py --emit-json
```
