---
type: "Dataset"
title: "predio_f888096c"
description: "Capa vectorial abt:predio_f888096c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f888096c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f888096c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/metadata.json"
    title: "Metadatos de abt:predio_f888096c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-02T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f888096c"
    alt_label:
      - "abt:predio_f888096c"
      - "geodatosbolivia_abt_geo_abt_predio_f888096c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f888096c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6788
      sha256: "7fa4f35b35d754e4d960a8d2c8db88dd748ae325b788505d72bd13225cf30bf0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f888096c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7693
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.994231, -17.826099, -65.989002, -17.82286]
---

# predio_f888096c

Capa vectorial abt:predio_f888096c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f888096c`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f888096c`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f888096c)[^archive]
- **Fecha de archivado:** `2026-12-02`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.994231, -17.826099, -65.989002, -17.82286]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f888096c) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f888096c`).
[^metadata]: Metadatos de abt:predio_f888096c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f888096c/datapackage.json`).
