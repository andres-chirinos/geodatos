---
type: "Dataset"
title: "Levantamientos Poligonales"
description: "Capa vectorial lev:levpoligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpoligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levpoligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/metadata.json"
    title: "Metadatos de lev:levpoligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamientos Poligonales"
    alt_label:
      - "lev:levpoligono"
      - "geodatosbolivia_lapaz_sit_lev_levpoligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpoligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 747592
      sha256: "b4ac3a0fff5790cd2cbe0ad3f270b8f5c21affd0e7fe976451a77b6dab95f8cc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpoligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3328756
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpoligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 242538
      sha256: "bdf92ad80400a152760a3b355f20736bdeec4a8ca28f582efe308bd95623224f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170877, -16.569218, -68.022273, -16.441343]
---

# Levantamientos Poligonales

Capa vectorial lev:levpoligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:levpoligono`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lev_levpoligono`](https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpoligono)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170877, -16.569218, -68.022273, -16.441343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levpoligono) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpoligono`).
[^metadata]: Metadatos de lev:levpoligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpoligono/datapackage.json`).
