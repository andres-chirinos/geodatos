---
type: "Dataset"
title: "predio_bd33c4aa"
description: "Capa vectorial abt:predio_bd33c4aa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_bd33c4aa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_bd33c4aa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/metadata.json"
    title: "Metadatos de abt:predio_bd33c4aa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_bd33c4aa"
    alt_label:
      - "abt:predio_bd33c4aa"
      - "geodatosbolivia_abt_geo_abt_predio_bd33c4aa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_bd33c4aa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2514
      sha256: "8949187bdda0a740f0507272fff1dece077f4a39af5cf1a0dc5b242b2603d651"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_bd33c4aa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 696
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.68258, -17.711265, -65.681183, -17.710089]
---

# predio_bd33c4aa

Capa vectorial abt:predio_bd33c4aa de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_bd33c4aa`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_bd33c4aa`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_bd33c4aa)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.68258, -17.711265, -65.681183, -17.710089]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_bd33c4aa) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_bd33c4aa`).
[^metadata]: Metadatos de abt:predio_bd33c4aa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_bd33c4aa/datapackage.json`).
