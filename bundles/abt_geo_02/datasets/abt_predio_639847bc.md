---
type: "Dataset"
title: "predio_639847bc"
description: "Capa vectorial abt:predio_639847bc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_639847bc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_639847bc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_639847bc/metadata.json"
    title: "Metadatos de abt:predio_639847bc en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_639847bc"
    alt_label:
      - "abt:predio_639847bc"
      - "geodatosbolivia_abt_geo_abt_predio_639847bc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_639847bc/dataset.geoparquet"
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
    spatial_bbox: [-62.951321, -18.131233, -62.919128, -18.113094]
---

# predio_639847bc

Capa vectorial abt:predio_639847bc de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_639847bc`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_639847bc`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_639847bc)[^archive]
- **Fecha de archivado:** `2026-09-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.951321, -18.131233, -62.919128, -18.113094]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_639847bc) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_639847bc`).
[^metadata]: Metadatos de abt:predio_639847bc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_639847bc/metadata.json`).
