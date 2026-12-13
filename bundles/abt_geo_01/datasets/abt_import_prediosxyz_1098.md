---
type: "Dataset"
title: "import_prediosxyz_1098"
description: "Capa vectorial abt:import_prediosxyz_1098 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prediosxyz_1098"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_prediosxyz_1098)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/metadata.json"
    title: "Metadatos de abt:import_prediosxyz_1098 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_prediosxyz_1098"
    alt_label:
      - "abt:import_prediosxyz_1098"
      - "geodatosbolivia_abt_geo_abt_import_prediosxyz_1098"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prediosxyz_1098/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8446
      sha256: "4636e6cc2ec0ecfd1e249339148c6e413e79ca5e7bd6d2edb270c78953f3639b"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prediosxyz_1098/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10542
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prediosxyz_1098/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22107
      sha256: "f02ee44a998f6b550300dd46de0603988ea751b38fe9e607e8103fdafc8978d8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.034161, -18.281549, -59.997118, -18.236496]
---

# import_prediosxyz_1098

Capa vectorial abt:import_prediosxyz_1098 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_prediosxyz_1098`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_prediosxyz_1098`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prediosxyz_1098)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-60.034161, -18.281549, -59.997118, -18.236496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_prediosxyz_1098) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prediosxyz_1098`).
[^metadata]: Metadatos de abt:import_prediosxyz_1098 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prediosxyz_1098/datapackage.json`).
