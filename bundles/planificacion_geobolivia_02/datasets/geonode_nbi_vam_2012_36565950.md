---
type: "Dataset"
title: "Indicadores Sociales (VAM-NBI) (2012)"
description: "Información geoespacial de los indicadores sociales de Pobreza, Necesidades Básicas Insatisfechas y Vulnerabilidad a la Seguridad Alimentaria a nivel municipal. Elaborado en base a datos del Censo 2012 por GeoBolivia con datos proporcionados por la Unidad de Análisis de Políticas Sociales y Económi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/metadata.json"
    title: "Metadatos de geonode:nbi_vam_2012_36565950 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores Sociales (VAM-NBI) (2012)"
    alt_label:
      - "geonode:nbi_vam_2012_36565950"
      - "geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8102649
      sha256: "3d070f5d8645858b528ea4c370696bd91c7c7648e79a8a89863d9406c5df2294"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27235075
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2049091
      sha256: "0515706d72725ad883fe40aa69d0abb8cd7c5b51568c08e5f1e061678d726e08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Indicadores Sociales (VAM-NBI) (2012)

Información geoespacial de los indicadores sociales de Pobreza, Necesidades Básicas Insatisfechas y Vulnerabilidad a la Seguridad Alimentaria a nivel municipal. Elaborado en base a datos del Censo 2012 por GeoBolivia con datos proporcionados por la Unidad de Análisis de Políticas Sociales y Económicas (UDAPE) y el Programa Mundial de Alimentos (PMA-ONU).

## Ficha técnica

- **Capa original:** `geonode:nbi_vam_2012_36565950`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nbi_vam_2012_36565950`).
[^metadata]: Metadatos de geonode:nbi_vam_2012_36565950 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_vam_2012_36565950/datapackage.json`).
