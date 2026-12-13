---
type: "Dataset"
title: "predio_f59f208c"
description: "Capa vectorial abt:predio_f59f208c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f59f208c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f59f208c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/metadata.json"
    title: "Metadatos de abt:predio_f59f208c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-20T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f59f208c"
    alt_label:
      - "abt:predio_f59f208c"
      - "geodatosbolivia_abt_geo_abt_predio_f59f208c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f59f208c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8565
      sha256: "f5904e2c8977c93a6ff888e40022fbf64ca62bde81f284735ddee18264d9c271"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f59f208c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13557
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.62746, -17.840307, -65.616577, -17.83036]
---

# predio_f59f208c

Capa vectorial abt:predio_f59f208c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f59f208c`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f59f208c`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f59f208c)[^archive]
- **Fecha de archivado:** `2026-11-20`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.62746, -17.840307, -65.616577, -17.83036]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f59f208c) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f59f208c`).
[^metadata]: Metadatos de abt:predio_f59f208c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f59f208c/datapackage.json`).
