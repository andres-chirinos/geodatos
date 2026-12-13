---
type: "Dataset"
title: "aji_cha"
description: "Capa vectorial iniaf:aji_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_aji_cha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_aji_cha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/metadata.json"
    title: "Metadatos de iniaf:aji_cha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aji_cha"
    alt_label:
      - "iniaf:aji_cha"
      - "geodatosbolivia_iniaf_geo_iniaf_aji_cha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_aji_cha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17666950
      sha256: "0c6debe63894262fabd5f33c790f405d4ad5cfd0f5cb75e2a1e3768951797a6c"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_aji_cha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93077963
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_aji_cha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6094065
      sha256: "16e9ecc58f22a24b7a2bf3d2847e082a72a6be1eaf0e7ec516788a4d18f095a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.713998, -21.919231, -63.451932, -17.62478]
---

# aji_cha

Capa vectorial iniaf:aji_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:aji_cha`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_aji_cha`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_aji_cha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-64.713998, -21.919231, -63.451932, -17.62478]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_aji_cha) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_aji_cha`).
[^metadata]: Metadatos de iniaf:aji_cha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_aji_cha/datapackage.json`).
