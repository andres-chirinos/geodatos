---
type: "Dataset"
title: "copaibo_chi"
description: "Capa vectorial iniaf:copaibo_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_copaibo_chi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_copaibo_chi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/metadata.json"
    title: "Metadatos de iniaf:copaibo_chi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "copaibo_chi"
    alt_label:
      - "iniaf:copaibo_chi"
      - "geodatosbolivia_iniaf_geo_iniaf_copaibo_chi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_copaibo_chi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2329897
      sha256: "bb5cad7e543d77a69c3cce9ae756832eec0ffcf4d6c50b0d8c96c366ff9b7589"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_copaibo_chi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16166851
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_copaibo_chi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 495050
      sha256: "b4ec7354494eb5e2353bfe6a74e5da3d6cb478b491b90ccc7d1bc35b656a1240"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.873109, -17.133884, -60.048966, -14.575647]
---

# copaibo_chi

Capa vectorial iniaf:copaibo_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:copaibo_chi`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_copaibo_chi`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_copaibo_chi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-64.873109, -17.133884, -60.048966, -14.575647]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_copaibo_chi) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_copaibo_chi`).
[^metadata]: Metadatos de iniaf:copaibo_chi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_copaibo_chi/datapackage.json`).
