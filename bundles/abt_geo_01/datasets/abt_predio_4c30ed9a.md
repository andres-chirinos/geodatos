---
type: "Dataset"
title: "predio_4c30ed9a"
description: "Capa vectorial abt:predio_4c30ed9a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4c30ed9a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4c30ed9a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/metadata.json"
    title: "Metadatos de abt:predio_4c30ed9a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-24T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_4c30ed9a"
    alt_label:
      - "abt:predio_4c30ed9a"
      - "geodatosbolivia_abt_geo_abt_predio_4c30ed9a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4c30ed9a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9145
      sha256: "3f4a78f810c85179bdd7e0206d422407812a0cc9d5d89fecf4e806a946f48fc8"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4c30ed9a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15049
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.549867, -17.813705, -65.534599, -17.801014]
---

# predio_4c30ed9a

Capa vectorial abt:predio_4c30ed9a de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_4c30ed9a`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_4c30ed9a`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4c30ed9a)[^archive]
- **Fecha de archivado:** `2026-11-24`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.549867, -17.813705, -65.534599, -17.801014]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4c30ed9a) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4c30ed9a`).
[^metadata]: Metadatos de abt:predio_4c30ed9a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4c30ed9a/datapackage.json`).
