---
type: "Dataset"
title: "maderables"
description: "Capa vectorial iniaf:maderables de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "iniaf_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_maderables"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_maderables)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/metadata.json"
    title: "Metadatos de iniaf:maderables en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "maderables"
    alt_label:
      - "iniaf:maderables"
      - "geodatosbolivia_iniaf_geo_iniaf_maderables"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_maderables/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16732198
      sha256: "f6ae7b889c793e1b06a4e5c90c3c591ac050370c7b4372842ee9694af1a4ff58"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_maderables/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51627159
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_maderables/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5057630
      sha256: "e9219f111e4bf0ff85ba2cdda2e53e44059f0d4c6b8c97bb9a6810495007b127"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/iniaf_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.106278, -17.477625, -59.4959, -13.659232]
---

# maderables

Capa vectorial iniaf:maderables de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:maderables`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_maderables`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_maderables)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35593
- **Extensión WGS84:** `[-65.106278, -17.477625, -59.4959, -13.659232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_maderables) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_maderables`).
[^metadata]: Metadatos de iniaf:maderables en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_maderables/datapackage.json`).
