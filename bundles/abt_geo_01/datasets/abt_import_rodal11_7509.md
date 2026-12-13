---
type: "Dataset"
title: "import_rodal11_7509"
description: "Capa vectorial abt:import_rodal11_7509 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal11_7509"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal11_7509)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/metadata.json"
    title: "Metadatos de abt:import_rodal11_7509 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal11_7509"
    alt_label:
      - "abt:import_rodal11_7509"
      - "geodatosbolivia_abt_geo_abt_import_rodal11_7509"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal11_7509/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6705
      sha256: "c5c38aad5b61099d7ec21e626847e1fe48810dcd67bb9b5b8cdb314462cda794"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal11_7509/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2024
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.142499, -17.638386, -65.141029, -17.636894]
---

# import_rodal11_7509

Capa vectorial abt:import_rodal11_7509 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal11_7509`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal11_7509`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal11_7509)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.142499, -17.638386, -65.141029, -17.636894]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal11_7509) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal11_7509`).
[^metadata]: Metadatos de abt:import_rodal11_7509 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal11_7509/datapackage.json`).
