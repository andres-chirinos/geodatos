---
type: "Dataset"
title: "predio_3eab295d"
description: "Capa vectorial abt:predio_3eab295d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3eab295d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3eab295d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/metadata.json"
    title: "Metadatos de abt:predio_3eab295d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_3eab295d"
    alt_label:
      - "abt:predio_3eab295d"
      - "geodatosbolivia_abt_geo_abt_predio_3eab295d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3eab295d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27111
      sha256: "6ee85eaef7dc12a6e76dc0b3a1022068a1f37663227f7b4031782bbc488da2cf"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_3eab295d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64074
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.156935, -14.898779, -67.111623, -14.848862]
---

# predio_3eab295d

Capa vectorial abt:predio_3eab295d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_3eab295d`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_3eab295d`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3eab295d)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.156935, -14.898779, -67.111623, -14.848862]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_3eab295d) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_3eab295d`).
[^metadata]: Metadatos de abt:predio_3eab295d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_3eab295d/datapackage.json`).
