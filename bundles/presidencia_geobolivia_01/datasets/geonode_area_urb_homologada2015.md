---
type: "Dataset"
title: "area_urb_homologada2015"
description: "Capa vectorial geonode:area_urb_homologada2015 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/metadata.json"
    title: "Metadatos de geonode:area_urb_homologada2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "area_urb_homologada2015"
    alt_label:
      - "geonode:area_urb_homologada2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 113218
      sha256: "d439e4896bd43d6ac92695d6850f2d0af22cd649c49b1f1a08a37811a946ec5c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 257852
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30296
      sha256: "3f07021574bfee5e64333513adb40a04fd993ab674a3c5be376692c96d15d5db"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.825417, -20.214519, -61.980335, -10.998433]
---

# area_urb_homologada2015

Capa vectorial geonode:area_urb_homologada2015 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:area_urb_homologada2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.825417, -20.214519, -61.980335, -10.998433]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_urb_homologada2015`).
[^metadata]: Metadatos de geonode:area_urb_homologada2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_urb_homologada2015/datapackage.json`).
