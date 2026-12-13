---
type: "Dataset"
title: "Población Ganadera Bovina en el Departamento de La Paz"
description: "La producción de la ganadería bovina en el departamento está distribuida en todas las zonas agroproductivas. Se identifican 3 áreas con potencial productivo de ganadería bovina, el área principal se ubica en los municipios circundantes al lago Titicaca (Altiplano Norte). La segunda área con potenci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/metadata.json"
    title: "Metadatos de geonode:agamdepaz_ganaderia_1_7a634db7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Ganadera Bovina en el Departamento de La Paz"
    alt_label:
      - "geonode:agamdepaz_ganaderia_1_7a634db7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1368184
      sha256: "456cc74777672da6b7f0b1a70def59d3527c2482e812261be6baa55ca749a71e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3870048
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215062
      sha256: "0e36a21aa04a9bf5f1ca5b2f3592d348dccde5106426502c8e48891924aaa2c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -66.732113, -11.849681]
---

# Población Ganadera Bovina en el Departamento de La Paz

La producción de la ganadería bovina en el departamento está distribuida en todas las zonas agroproductivas. Se identifican 3 áreas con potencial productivo de ganadería bovina, el área principal se ubica en los municipios circundantes al lago Titicaca (Altiplano Norte). La segunda área con potencial de producción se ubica entre las zonas de los Yungas del Norte (norte) y los municipios de la zona de la Amazonia. Existe también un potencial productivo en la zona del Altiplano Central.

## Ficha técnica

- **Capa original:** `geonode:agamdepaz_ganaderia_1_7a634db7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.645246, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_ganaderia_1_7a634db7`).
[^metadata]: Metadatos de geonode:agamdepaz_ganaderia_1_7a634db7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_ganaderia_1_7a634db7/datapackage.json`).
