---
type: "Dataset"
title: "ganado_chi"
description: "Capa vectorial iniaf:ganado_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_ganado_chi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_ganado_chi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/metadata.json"
    title: "Metadatos de iniaf:ganado_chi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ganado_chi"
    alt_label:
      - "iniaf:ganado_chi"
      - "geodatosbolivia_iniaf_geo_iniaf_ganado_chi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_ganado_chi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32032846
      sha256: "251a6fe56e82195e7141ed9e59c6ef6b74171c2f67c1534331560dd056f7107f"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_ganado_chi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 82486732
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_ganado_chi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4782005
      sha256: "e8bc003ef8d6be71f634846e8097f2d45c115ecad33d1edd119004dcff79e941"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.248708, -17.499137, -59.498026, -13.635528]
---

# ganado_chi

Capa vectorial iniaf:ganado_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:ganado_chi`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_ganado_chi`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_ganado_chi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-65.248708, -17.499137, -59.498026, -13.635528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_ganado_chi) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_ganado_chi`).
[^metadata]: Metadatos de iniaf:ganado_chi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_ganado_chi/datapackage.json`).
