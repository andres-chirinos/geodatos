---
type: "Dataset"
title: "planet_osm_polygon"
description: "Capa vectorial DEGEM:planet_osm_polygon de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/metadata.json"
    title: "Metadatos de DEGEM:planet_osm_polygon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "planet_osm_polygon"
    alt_label:
      - "DEGEM:planet_osm_polygon"
      - "geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62001779
      sha256: "6ac03b9a67d691921006f53f7e797287d3b63f201cf744c6e8c78cb70997cba5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 523768523
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 10118163
      sha256: "d5c9b58d44798fbb54d57cfd82a300b0f9e180fd15996e9b125c92304d354a11"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.538667, -23.866801, -46.368196, 8.043721]
---

# planet_osm_polygon

Capa vectorial DEGEM:planet_osm_polygon de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:planet_osm_polygon`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 323105
- **Extensión WGS84:** `[-79.538667, -23.866801, -46.368196, 8.043721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_polygon`).
[^metadata]: Metadatos de DEGEM:planet_osm_polygon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_polygon/datapackage.json`).
