---
type: "Dataset"
title: "predio_13aa87f7"
description: "Capa vectorial abt:predio_13aa87f7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_13aa87f7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_13aa87f7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/metadata.json"
    title: "Metadatos de abt:predio_13aa87f7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_13aa87f7"
    alt_label:
      - "abt:predio_13aa87f7"
      - "geodatosbolivia_abt_geo_abt_predio_13aa87f7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_13aa87f7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8330
      sha256: "4e8e1d17099fae6049f57b5a6a57bfd53f01b9a576a4a62f5bb99dc1f31d695a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_13aa87f7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4207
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.661335, -17.678897, -63.622233, -17.637504]
---

# predio_13aa87f7

Capa vectorial abt:predio_13aa87f7 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_13aa87f7`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_13aa87f7`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_13aa87f7)[^archive]
- **Fecha de archivado:** `2026-11-28`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.661335, -17.678897, -63.622233, -17.637504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_13aa87f7) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_13aa87f7`).
[^metadata]: Metadatos de abt:predio_13aa87f7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_13aa87f7/datapackage.json`).
