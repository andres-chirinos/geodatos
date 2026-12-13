---
type: "Dataset"
title: "sub_national_protected_natural_area"
description: "Capa vectorial mapbiomas-ecuador:sub_national_protected_natural_area de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:sub_national_protected_natural_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sub_national_protected_natural_area"
    alt_label:
      - "mapbiomas-ecuador:sub_national_protected_natural_area"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 126392
      sha256: "351f0aed6cc6694ea8b6d1e3ca4cf0c120e3193eb0f72f90bc0414af6899bbb7"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 645699
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40701
      sha256: "0b8283ff9004916551c2aff289342e581d59613964ccc09dccea8b2bda953209"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.4774, -4.1018, -77.5057, 0.7186]
---

# sub_national_protected_natural_area

Capa vectorial mapbiomas-ecuador:sub_national_protected_natural_area de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:sub_national_protected_natural_area`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-80.4774, -4.1018, -77.5057, 0.7186]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_sub_national_protected_natural_area`).
[^metadata]: Metadatos de mapbiomas-ecuador:sub_national_protected_natural_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_sub_national_protected_natural_area/datapackage.json`).
