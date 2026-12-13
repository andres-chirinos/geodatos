---
type: "Dataset"
title: "predio_14a75c1c"
description: "Capa vectorial abt:predio_14a75c1c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_14a75c1c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_14a75c1c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/metadata.json"
    title: "Metadatos de abt:predio_14a75c1c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_14a75c1c"
    alt_label:
      - "abt:predio_14a75c1c"
      - "geodatosbolivia_abt_geo_abt_predio_14a75c1c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_14a75c1c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4097
      sha256: "018ebab5e6c9c90be16ebbc66a65f0e583ab613a00c679224efd960a988bd34c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_14a75c1c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5419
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.034161, -18.281549, -59.997118, -18.236496]
---

# predio_14a75c1c

Capa vectorial abt:predio_14a75c1c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_14a75c1c`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_14a75c1c`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_14a75c1c)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-60.034161, -18.281549, -59.997118, -18.236496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_14a75c1c) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_14a75c1c`).
[^metadata]: Metadatos de abt:predio_14a75c1c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_14a75c1c/datapackage.json`).
