---
type: "Dataset"
title: "predio_74decb09"
description: "Capa vectorial abt:predio_74decb09 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_74decb09"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_74decb09)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/metadata.json"
    title: "Metadatos de abt:predio_74decb09 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-19T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_74decb09"
    alt_label:
      - "abt:predio_74decb09"
      - "geodatosbolivia_abt_geo_abt_predio_74decb09"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_74decb09/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14714
      sha256: "94fe28dfcee29b9ac508395519cdbd79aa37bc1b74487015b1ddae8fe52cf9a2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_74decb09/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28364
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.012236, -17.068508, -66.001279, -17.056829]
---

# predio_74decb09

Capa vectorial abt:predio_74decb09 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_74decb09`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_74decb09`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_74decb09)[^archive]
- **Fecha de archivado:** `2026-11-19`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.012236, -17.068508, -66.001279, -17.056829]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_74decb09) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_74decb09`).
[^metadata]: Metadatos de abt:predio_74decb09 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_74decb09/datapackage.json`).
