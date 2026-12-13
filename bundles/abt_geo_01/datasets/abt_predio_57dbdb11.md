---
type: "Dataset"
title: "predio_57dbdb11"
description: "Capa vectorial abt:predio_57dbdb11 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_57dbdb11"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_57dbdb11)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/metadata.json"
    title: "Metadatos de abt:predio_57dbdb11 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_57dbdb11"
    alt_label:
      - "abt:predio_57dbdb11"
      - "geodatosbolivia_abt_geo_abt_predio_57dbdb11"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_57dbdb11/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2230
      sha256: "73beeb8b0d5eeb5bf2d7d9884fd2104bcc726bba99b89fbce7581c23536609fb"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_57dbdb11/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 606
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_57dbdb11/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16992
      sha256: "7cadbdf506db7310a1b99d237f81fc5316262c0cee8c93f58118ba1e7d4a910d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.637389, -17.631206, -63.618606, -17.617213]
---

# predio_57dbdb11

Capa vectorial abt:predio_57dbdb11 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_57dbdb11`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_57dbdb11`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_57dbdb11)[^archive]
- **Fecha de archivado:** `2026-09-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.637389, -17.631206, -63.618606, -17.617213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_57dbdb11) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_57dbdb11`).
[^metadata]: Metadatos de abt:predio_57dbdb11 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_57dbdb11/datapackage.json`).
