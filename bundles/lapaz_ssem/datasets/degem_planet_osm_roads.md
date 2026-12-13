---
type: "Dataset"
title: "planet_osm_roads"
description: "Capa vectorial DEGEM:planet_osm_roads de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_roads"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_planet_osm_roads)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/metadata.json"
    title: "Metadatos de DEGEM:planet_osm_roads en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "planet_osm_roads"
    alt_label:
      - "DEGEM:planet_osm_roads"
      - "geodatosbolivia_lapaz_ssem_degem_planet_osm_roads"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_roads/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12010699
      sha256: "72ebc278572de30146a347fa6224c6214fc55522425f5e5819b3c751cce4a75e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_roads/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 77414793
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_planet_osm_roads/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3005112
      sha256: "21985e49331078292662d480aec9e9f197e8258831ef657485271e38df983b3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.13025, -23.866801, -57.226757, -9.432182]
---

# planet_osm_roads

Capa vectorial DEGEM:planet_osm_roads de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:planet_osm_roads`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_planet_osm_roads`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_roads)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 23302
- **Extensión WGS84:** `[-70.13025, -23.866801, -57.226757, -9.432182]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_planet_osm_roads) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_planet_osm_roads`).
[^metadata]: Metadatos de DEGEM:planet_osm_roads en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_planet_osm_roads/datapackage.json`).
