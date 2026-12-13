---
type: "Dataset"
title: "import_rodales_6389"
description: "Capa vectorial abt:import_rodales_6389 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6389"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_6389)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/metadata.json"
    title: "Metadatos de abt:import_rodales_6389 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_6389"
    alt_label:
      - "abt:import_rodales_6389"
      - "geodatosbolivia_abt_geo_abt_import_rodales_6389"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_6389/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7996
      sha256: "181c59b8d355a0b7984e9ae292280c69d6ad0b127f6e8aa978574c4b10b63e26"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_6389/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4822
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.058095, -17.690379, -65.055899, -17.687988]
---

# import_rodales_6389

Capa vectorial abt:import_rodales_6389 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_6389`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_6389`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6389)[^archive]
- **Fecha de archivado:** `2026-11-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.058095, -17.690379, -65.055899, -17.687988]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_6389) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_6389`).
[^metadata]: Metadatos de abt:import_rodales_6389 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_6389/datapackage.json`).
