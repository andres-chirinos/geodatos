---
type: "Dataset"
title: "predio_d2635fee"
description: "Capa vectorial abt:predio_d2635fee de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d2635fee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d2635fee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/metadata.json"
    title: "Metadatos de abt:predio_d2635fee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_d2635fee"
    alt_label:
      - "abt:predio_d2635fee"
      - "geodatosbolivia_abt_geo_abt_predio_d2635fee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d2635fee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5441
      sha256: "5f5ae1236b3935a2531dea72ed6f039e61d6b8ed40fb0fbdc9072e0eb2d8390a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d2635fee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3808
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.352442, -19.166141, -64.347888, -19.161258]
---

# predio_d2635fee

Capa vectorial abt:predio_d2635fee de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_d2635fee`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_d2635fee`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d2635fee)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.352442, -19.166141, -64.347888, -19.161258]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d2635fee) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d2635fee`).
[^metadata]: Metadatos de abt:predio_d2635fee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d2635fee/datapackage.json`).
