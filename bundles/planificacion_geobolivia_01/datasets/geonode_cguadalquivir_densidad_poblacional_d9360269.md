---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir – Densidad Poblacional por Microcuencas, Bolivia"
description: "Muestra la densidad de población de las microcuencas ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir, Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_densidad_poblacional_d9360269 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir – Densidad Poblacional por Microcuencas, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_densidad_poblacional_d9360269"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 468945
      sha256: "949859454bf92bd9df5743c86b3446b393be7b5e8b2b3806b78851a8b3e68c5f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1373630
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 168013
      sha256: "5e7a4a845b9d21f5dc5a9a651100e2a93fb2edcb7eb8abb08f979299f7f5a020"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director de la Cuenca Río Guadalquivir – Densidad Poblacional por Microcuencas, Bolivia

Muestra la densidad de población de las microcuencas ubicadas en el área del Plan Director de la Cuenca del Río Guadalquivir, Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_densidad_poblacional_d9360269`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_densidad_poblacional_d9360269`).
[^metadata]: Metadatos de geonode:cguadalquivir_densidad_poblacional_d9360269 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_densidad_poblacional_d9360269/datapackage.json`).
