---
type: "Dataset"
title: "planet_osm_point"
description: "Capa vectorial DEGEM:planet_osm_point de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_point"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_planet_osm_point)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/metadata.json"
    title: "Metadatos de DEGEM:planet_osm_point en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "planet_osm_point"
    alt_label:
      - "DEGEM:planet_osm_point"
      - "geodatosbolivia_lapaz_ssem_degem_planet_osm_point"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_point/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5034330
      sha256: "5279b60881c0e7b50cc610f4f9298662a6421586c24aeb25e41fe774d03a0344"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_point/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123789405
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_point/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1184925
      sha256: "2a5150e2780dfa8d59c54527367b449dc322b215396e78cf4894381e277366d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.603144, -23.694512, -57.50569, -9.667076]
---

# planet_osm_point

Capa vectorial DEGEM:planet_osm_point de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:planet_osm_point`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_planet_osm_point`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_point)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 97817
- **Extensión WGS84:** `[-69.603144, -23.694512, -57.50569, -9.667076]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_planet_osm_point) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_point`).
[^metadata]: Metadatos de DEGEM:planet_osm_point en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_point/datapackage.json`).
