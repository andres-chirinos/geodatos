---
type: "Dataset"
title: "predio_42fbb756"
description: "Capa vectorial abt:predio_42fbb756 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_42fbb756"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_42fbb756)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/metadata.json"
    title: "Metadatos de abt:predio_42fbb756 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_42fbb756"
    alt_label:
      - "abt:predio_42fbb756"
      - "geodatosbolivia_abt_geo_abt_predio_42fbb756"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_42fbb756/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13089
      sha256: "59304fe1fc6dd48994d324918e6ad7dd3b6cd6c2818895a5861dcb39b2613fc2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_42fbb756/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18441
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.713051, -17.705485, -65.693936, -17.683655]
---

# predio_42fbb756

Capa vectorial abt:predio_42fbb756 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_42fbb756`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_42fbb756`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_42fbb756)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.713051, -17.705485, -65.693936, -17.683655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_42fbb756) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_42fbb756`).
[^metadata]: Metadatos de abt:predio_42fbb756 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_42fbb756/datapackage.json`).
