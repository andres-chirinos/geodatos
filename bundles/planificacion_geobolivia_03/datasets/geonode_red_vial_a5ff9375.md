---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Red Víal"
description: "Información geoespacial del conjunto de caminos que estructuran el territorio boliviano, información consensuada con la Administradora Boliviana de Carreteras en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia. Este dato fue obtenido de su geoportal del Ministerio de Medio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/metadata.json"
    title: "Metadatos de geonode:red_vial_a5ff9375 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Red Víal"
    alt_label:
      - "geonode:red_vial_a5ff9375"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3827463
      sha256: "a11c1b5802013c5f59c318e40ecb64539ea0c6c933d8f7c5338a5ab924d95071"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9358490
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 382641
      sha256: "5b98f985475ba4c00ea057993e57d45d5e63b7721c7d5a5246f5f17ab99261df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.194077, -16.8275, -67.6625, -16.329789]
---

# PDC Cuenca Alta del río La Paz - Red Víal

Información geoespacial del conjunto de caminos que estructuran el territorio boliviano, información consensuada con la Administradora Boliviana de Carreteras en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:red_vial_a5ff9375`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 534
- **Extensión WGS84:** `[-68.194077, -16.8275, -67.6625, -16.329789]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_vial_a5ff9375`).
[^metadata]: Metadatos de geonode:red_vial_a5ff9375 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_vial_a5ff9375/datapackage.json`).
