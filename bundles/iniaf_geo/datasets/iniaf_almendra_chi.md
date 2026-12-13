---
type: "Dataset"
title: "almendra_chi"
description: "Capa vectorial iniaf:almendra_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_almendra_chi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_almendra_chi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/metadata.json"
    title: "Metadatos de iniaf:almendra_chi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "almendra_chi"
    alt_label:
      - "iniaf:almendra_chi"
      - "geodatosbolivia_iniaf_geo_iniaf_almendra_chi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_almendra_chi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1641205
      sha256: "addf8f159ae5c745784829861192bb022facf61dfaaf36f07570d13069e3a647"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_almendra_chi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15573999
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_almendra_chi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 470405
      sha256: "de39a7a4d73f0b32f37b3e5c45eaa5dbe930e9c5b0a2f74fd3b7abb077c8f36c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.447589, -17.361455, -59.498714, -13.772971]
---

# almendra_chi

Capa vectorial iniaf:almendra_chi de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:almendra_chi`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_almendra_chi`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_almendra_chi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-63.447589, -17.361455, -59.498714, -13.772971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_almendra_chi) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_almendra_chi`).
[^metadata]: Metadatos de iniaf:almendra_chi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_almendra_chi/datapackage.json`).
