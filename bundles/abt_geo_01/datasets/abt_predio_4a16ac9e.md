---
type: "Dataset"
title: "predio_4a16ac9e"
description: "Capa vectorial abt:predio_4a16ac9e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4a16ac9e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4a16ac9e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/metadata.json"
    title: "Metadatos de abt:predio_4a16ac9e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-25T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_4a16ac9e"
    alt_label:
      - "abt:predio_4a16ac9e"
      - "geodatosbolivia_abt_geo_abt_predio_4a16ac9e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4a16ac9e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4024
      sha256: "0fa96cec78542682ba4f3f9383753d7a30514d5377b45f06f5f341881dbe8605"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4a16ac9e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3816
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.554721, -17.483309, -65.552533, -17.479913]
---

# predio_4a16ac9e

Capa vectorial abt:predio_4a16ac9e de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_4a16ac9e`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_4a16ac9e`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4a16ac9e)[^archive]
- **Fecha de archivado:** `2026-11-25`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.554721, -17.483309, -65.552533, -17.479913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4a16ac9e) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4a16ac9e`).
[^metadata]: Metadatos de abt:predio_4a16ac9e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4a16ac9e/datapackage.json`).
