---
type: "Dataset"
title: "Red Geodesica"
description: "Capa vectorial lev:RedGeodesica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lev_redgeodesica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_redgeodesica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/metadata.json"
    title: "Metadatos de lev:RedGeodesica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Geodesica"
    alt_label:
      - "lev:RedGeodesica"
      - "geodatosbolivia_lapaz_sit_lev_redgeodesica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_redgeodesica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31936
      sha256: "69ae8219c79b5c8f93240a729e7baf81bfab7f836385be73b7ade322d0d515eb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_redgeodesica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 180690
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_redgeodesica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38017
      sha256: "07b7f851926b3143b9b53fb1e2cfe9bfe3ddcd387331067b7332d08895b7f0ce"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169668, -16.601706, -68.028428, -16.431969]
---

# Red Geodesica

Capa vectorial lev:RedGeodesica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:RedGeodesica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lev_redgeodesica`](https://archive.org/details/geodatosbolivia_lapaz_sit_lev_redgeodesica)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 365
- **Extensión WGS84:** `[-68.169668, -16.601706, -68.028428, -16.431969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_redgeodesica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lev_redgeodesica`).
[^metadata]: Metadatos de lev:RedGeodesica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_redgeodesica/datapackage.json`).
