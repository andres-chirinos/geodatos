---
type: "Dataset"
title: "Mapa de provincias fisiograficas de Bolivia, 2002"
description: "El mapa muestra las seis provincias fisiográficas de Bolivia, originadas por sus componentes geológicos, el proceso de moldeado de éstas formas son el efecto de causas internas, externas y los procesos erosivos como ser: los agentes hídricos, los agentes eólicos y los procesos antrópicos. Elaborado…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/metadata.json"
    title: "Metadatos de geonode:provinciasfisiograficas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de provincias fisiograficas de Bolivia, 2002"
    alt_label:
      - "geonode:provinciasfisiograficas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1267402
      sha256: "b8c89ba0eb054248a16d89cab87d84f24233ae45c1385e82a032068f1b80e98f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2690529
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 219611
      sha256: "28990598986cfe6ec74bad641e14cb0c8c42ded091e1c8ec72c895757af159b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de provincias fisiograficas de Bolivia, 2002

El mapa muestra las seis provincias fisiográficas de Bolivia, originadas por sus componentes geológicos, el proceso de moldeado de éstas formas son el efecto de causas internas, externas y los procesos erosivos como ser: los agentes hídricos, los agentes eólicos y los procesos antrópicos. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:provinciasfisiograficas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provinciasfisiograficas`).
[^metadata]: Metadatos de geonode:provinciasfisiograficas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provinciasfisiograficas/datapackage.json`).
