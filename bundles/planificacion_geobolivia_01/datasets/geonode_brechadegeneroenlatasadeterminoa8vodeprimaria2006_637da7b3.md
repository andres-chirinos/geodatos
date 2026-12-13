---
type: "Dataset"
title: "Brecha de género en la tasa de término a 8vo de primaria Bolivia (2006)"
description: "Información geoespacial de la brecha de género en la tasa de termino a 8vo de nivel primario, identificando a nivel municipal la diferencia entre la tasa de término bruta de la población de niñas y la tasa de término bruta de la población de niños. Elaborado por la Unidad de Análisis de Políticas S…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/metadata.json"
    title: "Metadatos de geonode:brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Brecha de género en la tasa de término a 8vo de primaria Bolivia (2006)"
    alt_label:
      - "geonode:brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7587039
      sha256: "4fb3a7d1e8685d48d13bdf1df3cbedcc782fd00645033d79104267d1af04c229"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24569645
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Brecha de género en la tasa de término a 8vo de primaria Bolivia (2006)

Información geoespacial de la brecha de género en la tasa de termino a 8vo de nivel primario, identificando a nivel municipal la diferencia entre la tasa de término bruta de la población de niñas y la tasa de término bruta de la población de niños. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, en base a datos del Sistema de Información Educativa (Ministerio de Educación y Culturas) y proyecciones (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_brechadegeneroenlatasadeterminoa8vodep_31c8b2fd5303`).
[^metadata]: Metadatos de geonode:brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_brechadegeneroenlatasadeterminoa8vodeprimaria2006_637da7b3/datapackage.json`).
