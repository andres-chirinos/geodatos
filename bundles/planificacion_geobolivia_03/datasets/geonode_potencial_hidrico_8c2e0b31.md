---
type: "Dataset"
title: "Potencial Hídrico de Bolivia (2017)"
description: "Potencial Hidroenergético de Bolivia, GWh/Km/año, desarrollado en el estudio Planificación Energética Rural para Bolivia de 1990, elaborado por ENERGETICA. Dato publicado el 27 noviembre del 2017 por Viceministerio de Electricidad y Energías Alternativas del Ministerio de Energías."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/metadata.json"
    title: "Metadatos de geonode:potencial_hidrico_8c2e0b31 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencial Hídrico de Bolivia (2017)"
    alt_label:
      - "geonode:potencial_hidrico_8c2e0b31"
      - "geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54422
      sha256: "1a275de71662184526874f17614772a128c61ceda983447b2b4769bc2e75276c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114089
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51660
      sha256: "f7e714f298f66a6addf377324ea530634a808558b214b08ee10b56d1a8cb9390"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640762, -22.896133, -57.458096, -9.680567]
---

# Potencial Hídrico de Bolivia (2017)

Potencial Hidroenergético de Bolivia, GWh/Km/año, desarrollado en el estudio Planificación Energética Rural para Bolivia de 1990, elaborado por ENERGETICA. Dato publicado el 27 noviembre del 2017 por Viceministerio de Electricidad y Energías Alternativas del Ministerio de Energías.

## Ficha técnica

- **Capa original:** `geonode:potencial_hidrico_8c2e0b31`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.640762, -22.896133, -57.458096, -9.680567]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_hidrico_8c2e0b31`).
[^metadata]: Metadatos de geonode:potencial_hidrico_8c2e0b31 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_hidrico_8c2e0b31/datapackage.json`).
