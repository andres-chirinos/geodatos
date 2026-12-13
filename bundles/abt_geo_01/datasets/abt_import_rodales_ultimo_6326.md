---
type: "Dataset"
title: "import_rodales_ultimo_6326"
description: "Capa vectorial abt:import_rodales_ultimo_6326 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/metadata.json"
    title: "Metadatos de abt:import_rodales_ultimo_6326 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_ultimo_6326"
    alt_label:
      - "abt:import_rodales_ultimo_6326"
      - "geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8021
      sha256: "9a3d64da745050bd9ecb121d0d2445ea822e5f3ad8b3ec8f1d2934c07789d58a"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7375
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.733662, -17.477278, -66.728206, -17.473948]
---

# import_rodales_ultimo_6326

Capa vectorial abt:import_rodales_ultimo_6326 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_ultimo_6326`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.733662, -17.477278, -66.728206, -17.473948]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_ultimo_6326`).
[^metadata]: Metadatos de abt:import_rodales_ultimo_6326 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ultimo_6326/datapackage.json`).
