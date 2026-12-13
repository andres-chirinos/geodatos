---
type: "Dataset"
title: "Mapa de vulnerabilidad en Bolivia, 2002"
description: "Este mapa temático presenta información relacionada al grado de desarrollo de una sociedad, es decir que una población mientras mayor sea el grado de desarrollo resulta ser menos vulnerable a partir de esto se genero una cobertura de áreas que muestran el grado de vulnerabilidad en función a la pre…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/metadata.json"
    title: "Metadatos de geonode:vulnerabilidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de vulnerabilidad en Bolivia, 2002"
    alt_label:
      - "geonode:vulnerabilidad"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 86475
      sha256: "93a8d31492d620aee1cbbc74da300bdd0ccb5aa969bd33b29d460e69e4c4a224"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 247306
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92119
      sha256: "47c74f341302da4014f04016e1c0b5be00cb4457b8e9f62357ca0fb8f83cd32d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.661614, -22.891706, -57.489432, -9.648087]
---

# Mapa de vulnerabilidad en Bolivia, 2002

Este mapa temático presenta información relacionada al grado de desarrollo de una sociedad, es decir que una población mientras mayor sea el grado de desarrollo resulta ser menos vulnerable a partir de esto se genero una cobertura de áreas que muestran el grado de vulnerabilidad en función a la presencia o ausencia de asentamientos humanos, representada en siete categorías desde muy baja hasta zonas de muy alta vulnerabilidad. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:vulnerabilidad`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.661614, -22.891706, -57.489432, -9.648087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vulnerabilidad`).
[^metadata]: Metadatos de geonode:vulnerabilidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vulnerabilidad/datapackage.json`).
