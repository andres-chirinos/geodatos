---
type: "Dataset"
title: "soya_cha"
description: "Capa vectorial iniaf:soya_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_soya_cha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_soya_cha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/metadata.json"
    title: "Metadatos de iniaf:soya_cha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "soya_cha"
    alt_label:
      - "iniaf:soya_cha"
      - "geodatosbolivia_iniaf_geo_iniaf_soya_cha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_soya_cha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6177105
      sha256: "011340870b65e2e895188efd6095fed32273a3c0b3d9f5c777e5f77dbf86b461"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_soya_cha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17234012
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_soya_cha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1533265
      sha256: "48a1505012a1468bd00158c23a84c92c08ac9221c1c7cf26d75d7adfc0299ba0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.196806, -21.975095, -62.343791, -19.074876]
---

# soya_cha

Capa vectorial iniaf:soya_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:soya_cha`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_soya_cha`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_soya_cha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-64.196806, -21.975095, -62.343791, -19.074876]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_soya_cha) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_soya_cha`).
[^metadata]: Metadatos de iniaf:soya_cha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_cha/datapackage.json`).
