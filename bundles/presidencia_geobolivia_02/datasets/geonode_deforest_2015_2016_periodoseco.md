---
type: "Dataset"
title: "deforest_2015_2016_periodoseco"
description: "Capa vectorial geonode:deforest_2015_2016_periodoseco de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/metadata.json"
    title: "Metadatos de geonode:deforest_2015_2016_periodoseco en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "deforest_2015_2016_periodoseco"
    alt_label:
      - "geonode:deforest_2015_2016_periodoseco"
      - "geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9611764
      sha256: "7e07e8e960f55a2b84ed80dbfbbae281a24c29d43d5355781629d5ff14a7f7b3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31274683
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1680656
      sha256: "f90e9d848513ef34f3b00f13d5b22ac5527193af2612391c4d4165526573b764"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.561549, -22.681333, -57.672714, -9.835401]
---

# deforest_2015_2016_periodoseco

Capa vectorial geonode:deforest_2015_2016_periodoseco de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:deforest_2015_2016_periodoseco`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35919
- **Extensión WGS84:** `[-69.561549, -22.681333, -57.672714, -9.835401]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_deforest_2015_2016_periodoseco`).
[^metadata]: Metadatos de geonode:deforest_2015_2016_periodoseco en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_deforest_2015_2016_periodoseco/datapackage.json`).
