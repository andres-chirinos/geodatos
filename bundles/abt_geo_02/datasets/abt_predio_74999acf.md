---
type: "Dataset"
title: "predio_74999acf"
description: "Capa vectorial abt:predio_74999acf de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_74999acf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_74999acf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74999acf/metadata.json"
    title: "Metadatos de abt:predio_74999acf en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_74999acf"
    alt_label:
      - "abt:predio_74999acf"
      - "geodatosbolivia_abt_geo_abt_predio_74999acf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_74999acf/dataset.geoparquet"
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
    spatial_bbox: [-62.727535, -17.747318, -62.71537, -17.728233]
---

# predio_74999acf

Capa vectorial abt:predio_74999acf de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_74999acf`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_74999acf`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_74999acf)[^archive]
- **Fecha de archivado:** `2026-09-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.727535, -17.747318, -62.71537, -17.728233]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_74999acf) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_74999acf`).
[^metadata]: Metadatos de abt:predio_74999acf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74999acf/metadata.json`).
