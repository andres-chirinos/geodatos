---
type: "Dataset"
title: "import_rodales_ok_5676"
description: "Capa vectorial abt:import_rodales_ok_5676 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_ok_5676"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_ok_5676)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/metadata.json"
    title: "Metadatos de abt:import_rodales_ok_5676 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodales_ok_5676"
    alt_label:
      - "abt:import_rodales_ok_5676"
      - "geodatosbolivia_abt_geo_abt_import_rodales_ok_5676"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_ok_5676/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15507
      sha256: "ffc6c2d736e1fadccc1635a48647e5081c613e78e22c585ef4f9ba687487a64e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodales_ok_5676/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12605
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.180711, -16.845964, -65.17036, -16.842041]
---

# import_rodales_ok_5676

Capa vectorial abt:import_rodales_ok_5676 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodales_ok_5676`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodales_ok_5676`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_ok_5676)[^archive]
- **Fecha de archivado:** `2026-11-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-65.180711, -16.845964, -65.17036, -16.842041]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodales_ok_5676) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodales_ok_5676`).
[^metadata]: Metadatos de abt:import_rodales_ok_5676 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodales_ok_5676/datapackage.json`).
