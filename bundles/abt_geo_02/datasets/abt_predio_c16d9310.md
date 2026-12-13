---
type: "Dataset"
title: "predio_c16d9310"
description: "Capa vectorial abt:predio_c16d9310 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c16d9310"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_c16d9310)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c16d9310/metadata.json"
    title: "Metadatos de abt:predio_c16d9310 en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-09T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_c16d9310"
    alt_label:
      - "abt:predio_c16d9310"
      - "geodatosbolivia_abt_geo_abt_predio_c16d9310"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_c16d9310/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-62.950722, -18.1313, -62.919189, -18.113184]
---

# predio_c16d9310

Capa vectorial abt:predio_c16d9310 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_c16d9310`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_c16d9310`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c16d9310)[^archive]
- **Fecha de archivado:** `2026-09-09`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-62.950722, -18.1313, -62.919189, -18.113184]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_c16d9310) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_c16d9310`).
[^metadata]: Metadatos de abt:predio_c16d9310 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_c16d9310/metadata.json`).
