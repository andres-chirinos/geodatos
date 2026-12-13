---
type: "Dataset"
title: "predio_26b6223d"
description: "Capa vectorial abt:predio_26b6223d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_26b6223d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_26b6223d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/metadata.json"
    title: "Metadatos de abt:predio_26b6223d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_26b6223d"
    alt_label:
      - "abt:predio_26b6223d"
      - "geodatosbolivia_abt_geo_abt_predio_26b6223d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_26b6223d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10857
      sha256: "dfb60cec9aa63f0b314a7d6fbc17a084c72cc1b1d2cf7bd3935debd8ddb83332"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_26b6223d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20515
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.612129, -17.811299, -65.606402, -17.803483]
---

# predio_26b6223d

Capa vectorial abt:predio_26b6223d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_26b6223d`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_26b6223d`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_26b6223d)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.612129, -17.811299, -65.606402, -17.803483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_26b6223d) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_26b6223d`).
[^metadata]: Metadatos de abt:predio_26b6223d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_26b6223d/datapackage.json`).
