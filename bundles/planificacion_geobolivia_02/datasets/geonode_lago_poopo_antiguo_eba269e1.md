---
type: "Dataset"
title: "Área Antigua del Lago Poopó del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial del área antigua del Lago Poopo, elaborado por el Instituto Geográfico Militar – IGM Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/metadata.json"
    title: "Metadatos de geonode:lago_poopo_antiguo_eba269e1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Antigua del Lago Poopó del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:lago_poopo_antiguo_eba269e1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10772
      sha256: "20ba7ae8a77bbc8ba81f1c96a63f4d4cff6b1e6003ac5d016860d18eead3321c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15462
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25920
      sha256: "5ba2804f4e7d2cfdb2529b348e63248a8cef1719e5b439ca1d2525b15dd9398a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.415318, -19.17942, -66.834374, -18.454166]
---

# Área Antigua del Lago Poopó del Estado Plurinacional de Bolivia (2016)

Información geoespacial del área antigua del Lago Poopo, elaborado por el Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:lago_poopo_antiguo_eba269e1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.415318, -19.17942, -66.834374, -18.454166]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lago_poopo_antiguo_eba269e1`).
[^metadata]: Metadatos de geonode:lago_poopo_antiguo_eba269e1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lago_poopo_antiguo_eba269e1/datapackage.json`).
