---
type: "Dataset"
title: "predio_b70928fb"
description: "Capa vectorial abt:predio_b70928fb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b70928fb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b70928fb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/metadata.json"
    title: "Metadatos de abt:predio_b70928fb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_b70928fb"
    alt_label:
      - "abt:predio_b70928fb"
      - "geodatosbolivia_abt_geo_abt_predio_b70928fb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b70928fb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3034
      sha256: "ec9888626ed5714f316f6f84916fff5c00fc4e7bdc57ba294437b5791df9db5a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_b70928fb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1451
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.561792, -17.493396, -65.558408, -17.490633]
---

# predio_b70928fb

Capa vectorial abt:predio_b70928fb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_b70928fb`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_b70928fb`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b70928fb)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.561792, -17.493396, -65.558408, -17.490633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_b70928fb) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_b70928fb`).
[^metadata]: Metadatos de abt:predio_b70928fb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_b70928fb/datapackage.json`).
