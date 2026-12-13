---
type: "Dataset"
title: "Puntos de Control"
description: "Puntos de control para levantamientos georreferenciados."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpuntocontrol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levpuntocontrol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/metadata.json"
    title: "Metadatos de lev:levpuntocontrol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de Control"
    alt_label:
      - "lev:levpuntocontrol"
      - "geodatosbolivia_lapaz_sit_lev_levpuntocontrol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpuntocontrol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 376898
      sha256: "e04bbd9394f29db1ceb665851b4a2c2256c3850443810bb65bdc0ee11de454bc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpuntocontrol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3195068
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpuntocontrol/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88671
      sha256: "051566871c7f77296a7b2ddeb19c98204a8fb09fc17d29cd914be700e71f55f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170616, -82.639754, -61.843423, -16.425193]
---

# Puntos de Control

Puntos de control para levantamientos georreferenciados.

## Ficha técnica

- **Capa original:** `lev:levpuntocontrol`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lev_levpuntocontrol`](https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpuntocontrol)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170616, -82.639754, -61.843423, -16.425193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levpuntocontrol) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpuntocontrol`).
[^metadata]: Metadatos de lev:levpuntocontrol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpuntocontrol/datapackage.json`).
