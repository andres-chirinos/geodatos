---
type: "Dataset"
title: "predio_6aaf3e76"
description: "Capa vectorial abt:predio_6aaf3e76 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_6aaf3e76"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_6aaf3e76)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/metadata.json"
    title: "Metadatos de abt:predio_6aaf3e76 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_6aaf3e76"
    alt_label:
      - "abt:predio_6aaf3e76"
      - "geodatosbolivia_abt_geo_abt_predio_6aaf3e76"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_6aaf3e76/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4997
      sha256: "6a9cc6ee55936dfb4de907df0e3027d0e31a411e83f74e97da94dec6d4a25b71"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_6aaf3e76/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2495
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.617263, -17.735727, -65.614186, -17.732908]
---

# predio_6aaf3e76

Capa vectorial abt:predio_6aaf3e76 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_6aaf3e76`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_6aaf3e76`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_6aaf3e76)[^archive]
- **Fecha de archivado:** `2026-11-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.617263, -17.735727, -65.614186, -17.732908]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_6aaf3e76) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_6aaf3e76`).
[^metadata]: Metadatos de abt:predio_6aaf3e76 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_6aaf3e76/datapackage.json`).
