---
type: "Dataset"
title: "pasto_cha"
description: "Capa vectorial iniaf:pasto_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_pasto_cha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_pasto_cha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/metadata.json"
    title: "Metadatos de iniaf:pasto_cha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pasto_cha"
    alt_label:
      - "iniaf:pasto_cha"
      - "geodatosbolivia_iniaf_geo_iniaf_pasto_cha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_pasto_cha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16102646
      sha256: "639b9f922c974fdac36a7cfbe211b70ffa7352fd47acf272735b9c266c39a7c9"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_pasto_cha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44380322
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_pasto_cha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5585833
      sha256: "8af551f26ef7474afef37afd42aecb2b9baabb62bc7f89684eb0886003a1e5d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.76718, -21.975178, -63.246292, -17.825033]
---

# pasto_cha

Capa vectorial iniaf:pasto_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:pasto_cha`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_pasto_cha`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_pasto_cha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-64.76718, -21.975178, -63.246292, -17.825033]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_pasto_cha) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_pasto_cha`).
[^metadata]: Metadatos de iniaf:pasto_cha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_pasto_cha/datapackage.json`).
