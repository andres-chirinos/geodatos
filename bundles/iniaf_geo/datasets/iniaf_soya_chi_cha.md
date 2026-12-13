---
type: "Dataset"
title: "soya_chi_cha"
description: "Capa vectorial iniaf:soya_chi_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/metadata.json"
    title: "Metadatos de iniaf:soya_chi_cha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "soya_chi_cha"
    alt_label:
      - "iniaf:soya_chi_cha"
      - "geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32109510
      sha256: "c51ce1f78104552317d0a3a2b7f0e5912b87acb90cfe54d2c4da709eee6fc68a"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 94501242
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6176891
      sha256: "c53709cbbd87ff9998e73e13dae8b52fef34fcc6ef0a8121d391b3ccc7a79200"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.165986, -21.975095, -59.495711, -13.811283]
---

# soya_chi_cha

Capa vectorial iniaf:soya_chi_cha de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:soya_chi_cha`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5710
- **Extensión WGS84:** `[-65.165986, -21.975095, -59.495711, -13.811283]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_soya_chi_cha`).
[^metadata]: Metadatos de iniaf:soya_chi_cha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_soya_chi_cha/datapackage.json`).
