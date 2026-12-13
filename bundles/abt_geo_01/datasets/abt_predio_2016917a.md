---
type: "Dataset"
title: "predio_2016917a"
description: "Capa vectorial abt:predio_2016917a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2016917a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2016917a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/metadata.json"
    title: "Metadatos de abt:predio_2016917a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-27T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_2016917a"
    alt_label:
      - "abt:predio_2016917a"
      - "geodatosbolivia_abt_geo_abt_predio_2016917a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2016917a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4848
      sha256: "8071492cb33837b46335c58ef288d4ea6bff28ce19eef77a43f1e942a6bf30f3"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_2016917a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2203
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.701364, -19.179715, -64.698603, -19.17763]
---

# predio_2016917a

Capa vectorial abt:predio_2016917a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_2016917a`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_2016917a`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2016917a)[^archive]
- **Fecha de archivado:** `2026-11-27`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.701364, -19.179715, -64.698603, -19.17763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_2016917a) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_2016917a`).
[^metadata]: Metadatos de abt:predio_2016917a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_2016917a/datapackage.json`).
