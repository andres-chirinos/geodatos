---
type: "Dataset"
title: "U.S._High_Tide_Flooding_Projection_Scenarios"
description: "Capa vectorial EEUU_pr:u.s._high_tide_flooding_projection_scenarios de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/eeuu_pr_u_s_high_tide_flooding_projection_scenarios/metadata.json"
    title: "Metadatos de EEUU_pr:u.s._high_tide_flooding_projection_scenarios en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "U.S._High_Tide_Flooding_Projection_Scenarios"
    alt_label:
      - "EEUU_pr:u.s._high_tide_flooding_projection_scenarios"
      - "geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 215514
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3886435
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-177.36, -14.28, 167.74, 48.86]
---

# U.S._High_Tide_Flooding_Projection_Scenarios

Capa vectorial EEUU_pr:u.s._high_tide_flooding_projection_scenarios de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `EEUU_pr:u.s._high_tide_flooding_projection_scenarios`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 9999
- **Extensión WGS84:** `[-177.36, -14.28, 167.74, 48.86]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_eeuu_pr_u_s_high_tide_flooding_projection_scenarios`).
[^metadata]: Metadatos de EEUU_pr:u.s._high_tide_flooding_projection_scenarios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/eeuu_pr_u_s_high_tide_flooding_projection_scenarios/metadata.json`).
